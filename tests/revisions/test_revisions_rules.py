from datetime import date, timedelta
import pytest
from playwright.sync_api import Page, expect

from tests.helpers.api_client import ApiClient
from tests.pages.catalog_page import CatalogPage
from tests.pages.detail_page import DetailPage
from tests.pages.revision_page import RevisionPage

TODAY_STR = date.today().isoformat()
YESTERDAY_STR = (date.today() - timedelta(days=1)).isoformat()
TWO_DAYS_AGO_STR = (date.today() - timedelta(days=2)).isoformat()
TOMORROW_STR = (date.today() + timedelta(days=1)).isoformat()


@pytest.mark.revisions
@pytest.mark.ui
def test_revisions_happy_path_complete_with_oil_change(
    authenticated_page: Page,
    catalog_page: CatalogPage,
    detail_page: DetailPage,
    revision_page: RevisionPage,
):
    """Fluxo feliz UI: concluir revisao valida com troca de oleo (RN01-RN05)."""
    catalog_page.open_vehicle("Chevrolet Onix")
    expect(detail_page.view).to_be_visible()
    detail_page.start_review()
    expect(revision_page.view).to_be_visible()

    revision_page.fill_form(
        mileage="45000",
        date=TODAY_STR,
        revision_type="preventiva",
        oil_changed=True,
        oil_type="5W-30 Sintetico",
        oil_quantity="3.5",
        notes="Revisao dos 45 mil km concluida sem intercorrencias.",
    )
    revision_page.complete_review()

    expect(revision_page.error_box).to_be_hidden()
    expect(revision_page.history_items()).to_have_count(1)
    expect(revision_page.history_items().first).to_contain_text("45000 km")


@pytest.mark.revisions
@pytest.mark.api
@pytest.mark.parametrize("mileage", [0, 999999])
def test_rn01_mileage_valid_boundaries(api_client: ApiClient, mileage: int):
    """RN01: Quilometragem nos limites validos (0 e 999999) deve ser aceita."""
    res = api_client.create_revision(
        1,
        {
            "mileage": mileage,
            "date": TODAY_STR,
            "type": "preventiva",
            "oilChanged": False,
            "notes": "",
            "status": "completed",
        },
    )
    assert res.status in (200, 201), f"Esperado 200/201 para km={mileage}, obtido {res.status}"


@pytest.mark.revisions
@pytest.mark.api
@pytest.mark.parametrize(
    "mileage",
    [
        pytest.param(
            -1,
            marks=[
                pytest.mark.bug,
                pytest.mark.xfail(
                    strict=True,
                    reason="Expoe [BUG-11]: API aceita quilometragem negativa (-1) em violacao a RN01.",
                ),
            ],
        ),
        pytest.param(
            1000000,
            marks=[
                pytest.mark.bug,
                pytest.mark.xfail(
                    strict=True,
                    reason="Expoe [BUG-08]: API aceita quilometragem acima de 999999 (1000000) em violacao a RN01.",
                ),
            ],
        ),
        10.5,
    ],
)
def test_rn01_mileage_invalid_boundaries(api_client: ApiClient, mileage):
    """RN01: Quilometragem fora do intervalo [0, 999999] ou decimal deve ser rejeitada."""
    res = api_client.create_revision(
        1,
        {
            "mileage": mileage,
            "date": TODAY_STR,
            "type": "preventiva",
            "oilChanged": False,
            "notes": "",
            "status": "completed",
        },
    )
    assert res.status == 400, f"Esperado 400 para km={mileage}, obtido {res.status}: {res.text()}"


@pytest.mark.revisions
@pytest.mark.api
@pytest.mark.parametrize("mileage", ["", None])
def test_rn01_mileage_empty_or_null_rejected_on_complete(api_client: ApiClient, mileage):
    """RN01: Quilometragem vazia ou nula deve ser rejeitada ao concluir revisao."""
    res = api_client.create_revision(
        1,
        {
            "mileage": mileage,
            "date": TODAY_STR,
            "type": "preventiva",
            "oilChanged": False,
            "notes": "",
            "status": "completed",
        },
    )
    assert res.status == 400, f"Esperado 400 para km={mileage!r}, obtido {res.status}: {res.text()}"


@pytest.mark.revisions
@pytest.mark.api
def test_rn02_date_today_is_valid(api_client: ApiClient):
    """RN02: Data igual a hoje deve ser aceita."""
    res = api_client.create_revision(
        1,
        {
            "mileage": 10000,
            "date": TODAY_STR,
            "type": "corretiva",
            "oilChanged": False,
            "notes": "",
            "status": "completed",
        },
    )
    assert res.status in (200, 201)


@pytest.mark.revisions
@pytest.mark.api
@pytest.mark.bug
@pytest.mark.xfail(
    strict=True,
    reason="Expoe [BUG-09]: API aceita data futura em violacao a RN02.",
)
def test_bug09_rn02_future_date_must_be_rejected(api_client: ApiClient):
    """Expoe [BUG-09] / RN02: Data no futuro (amanha) deve ser rejeitada."""
    res = api_client.create_revision(
        1,
        {
            "mileage": 10000,
            "date": TOMORROW_STR,
            "type": "corretiva",
            "oilChanged": False,
            "notes": "",
            "status": "completed",
        },
    )
    assert res.status == 400, f"Data futura {TOMORROW_STR} foi aceita com status {res.status}"


@pytest.mark.revisions
@pytest.mark.api
@pytest.mark.parametrize(
    "invalid_date",
    [
        "",
        pytest.param(
            "2026-02-31",
            marks=[
                pytest.mark.bug,
                pytest.mark.xfail(
                    strict=True,
                    reason="Expoe [BUG-10]: API aceita data inexistente ('2026-02-31') com status 201.",
                ),
            ],
        ),
    ],
)
def test_rn02_empty_or_invalid_date_rejected(api_client: ApiClient, invalid_date: str):
    """RN02: Data vazia ou inexistente (ex.: 2026-02-31) deve ser rejeitada ao concluir."""
    res = api_client.create_revision(
        1,
        {
            "mileage": 10000,
            "date": invalid_date,
            "type": "corretiva",
            "oilChanged": False,
            "notes": "",
            "status": "completed",
        },
    )
    assert res.status == 400, f"Esperado 400 para data={invalid_date!r}, obtido {res.status}"


@pytest.mark.revisions
@pytest.mark.api
@pytest.mark.parametrize("rev_type", ["preventiva", "corretiva", "inspecao"])
def test_rn03_valid_revision_types(api_client: ApiClient, rev_type: str):
    """RN03: Tipos validos (preventiva, corretiva, inspecao) devem ser aceitos."""
    res = api_client.create_revision(
        1,
        {
            "mileage": 12000,
            "date": TODAY_STR,
            "type": rev_type,
            "oilChanged": False,
            "notes": "",
            "status": "completed",
        },
    )
    assert res.status in (200, 201)


@pytest.mark.revisions
@pytest.mark.api
@pytest.mark.parametrize("rev_type", ["", "emergencial"])
def test_rn03_invalid_revision_types_rejected(api_client: ApiClient, rev_type: str):
    """RN03: Tipo vazio ou invalido deve ser rejeitado ao concluir."""
    res = api_client.create_revision(
        1,
        {
            "mileage": 12000,
            "date": TODAY_STR,
            "type": rev_type,
            "oilChanged": False,
            "notes": "",
            "status": "completed",
        },
    )
    assert res.status == 400


@pytest.mark.revisions
@pytest.mark.api
@pytest.mark.parametrize("oil_qty", [0.1, 10])
def test_rn04_oil_quantity_valid_boundaries(api_client: ApiClient, oil_qty: float):
    """RN04: Quantidade de oleo nos limites validos (> 0 e <= 10L) deve ser aceita."""
    res = api_client.create_revision(
        1,
        {
            "mileage": 20000,
            "date": TODAY_STR,
            "type": "preventiva",
            "oilChanged": True,
            "oilType": "5W-30",
            "oilQuantity": oil_qty,
            "notes": "",
            "status": "completed",
        },
    )
    assert res.status in (200, 201)


@pytest.mark.revisions
@pytest.mark.api
@pytest.mark.parametrize("oil_qty", [0, 10.1])
def test_rn04_oil_quantity_invalid_boundaries(api_client: ApiClient, oil_qty: float):
    """RN04: Quantidade de oleo <= 0 ou > 10L deve ser rejeitada."""
    res = api_client.create_revision(
        1,
        {
            "mileage": 20000,
            "date": TODAY_STR,
            "type": "preventiva",
            "oilChanged": True,
            "oilType": "5W-30",
            "oilQuantity": oil_qty,
            "notes": "",
            "status": "completed",
        },
    )
    assert res.status == 400


@pytest.mark.revisions
@pytest.mark.api
@pytest.mark.bug
@pytest.mark.xfail(
    strict=True,
    reason="Expoe [BUG-12] (RN04): API aceita oilChanged=True com oilType vazio ou oilQuantity ausente.",
)
@pytest.mark.parametrize(
    "oil_type,oil_qty",
    [
        ("", 3.5),
        ("5W-30", None),
    ],
)
def test_bug12_rn04_oil_fields_required_when_oil_changed(
    api_client: ApiClient, oil_type: str, oil_qty
):
    """RN04: Tipo e quantidade de oleo sao obrigatorios quando oilChanged=True."""
    res = api_client.create_revision(
        1,
        {
            "mileage": 20000,
            "date": TODAY_STR,
            "type": "preventiva",
            "oilChanged": True,
            "oilType": oil_type,
            "oilQuantity": oil_qty,
            "notes": "",
            "status": "completed",
        },
    )
    assert res.status == 400, (
        f"Esperado 400 para oilType={oil_type!r}, oilQuantity={oil_qty!r}, obtido {res.status}"
    )


@pytest.mark.revisions
@pytest.mark.api
def test_rn05_notes_300_chars_is_valid(api_client: ApiClient):
    """RN05: Observacoes com exatamente 300 caracteres devem ser aceitas."""
    notes_300 = "A" * 300
    res = api_client.create_revision(
        1,
        {
            "mileage": 30000,
            "date": TODAY_STR,
            "type": "inspecao",
            "oilChanged": False,
            "notes": notes_300,
            "status": "completed",
        },
    )
    assert res.status in (200, 201)
    body = res.json()
    saved = body.get("data", body)
    assert len(saved.get("notes", "")) == 300


@pytest.mark.revisions
@pytest.mark.api
@pytest.mark.bug
@pytest.mark.xfail(
    strict=True,
    reason="Expoe [BUG-13]: API trunca silenciosamente observacoes com mais de 300 caracteres em vez de retornar erro (RN05).",
)
def test_bug13_rn05_notes_301_chars_must_return_error_not_truncate(api_client: ApiClient):
    """Expoe [BUG-13] / RN05: 301 caracteres devem gerar erro 400, nunca truncamento silencioso."""
    notes_301 = "B" * 301
    res = api_client.create_revision(
        1,
        {
            "mileage": 30000,
            "date": TODAY_STR,
            "type": "inspecao",
            "oilChanged": False,
            "notes": notes_301,
            "status": "completed",
        },
    )
    assert res.status == 400, (
        f"Esperado 400 para 301 chars (RN05), obtido {res.status} com truncamento silencioso."
    )


@pytest.mark.revisions
@pytest.mark.api
def test_rn06_draft_can_be_incomplete_and_edited_to_completed(api_client: ApiClient):
    """RN06: Rascunho pode ser salvo incompleto e posteriormente editado/concluido."""
    draft_res = api_client.create_revision(
        1,
        {
            "mileage": "",
            "date": "",
            "type": "",
            "oilChanged": False,
            "notes": "Rascunho inicial",
            "status": "draft",
        },
    )
    assert draft_res.status in (200, 201)
    draft_body = draft_res.json()
    draft = draft_body.get("data", draft_body)
    rev_id = draft["id"]

    update_res = api_client.update_revision(
        rev_id,
        {
            "mileage": 50000,
            "date": TODAY_STR,
            "type": "preventiva",
            "oilChanged": False,
            "notes": "Rascunho concluido",
            "status": "completed",
        },
    )
    assert update_res.status == 200
    updated_body = update_res.json()
    updated = updated_body.get("data", updated_body)
    assert updated["status"] == "completed"


@pytest.mark.revisions
@pytest.mark.api
@pytest.mark.bug
@pytest.mark.xfail(
    strict=True,
    reason="Expoe [BUG-15] (RN06): API permite editar e reverter revisao concluida para rascunho (status 200).",
)
def test_bug15_rn06_completed_revision_cannot_be_edited_or_reverted_to_draft(api_client: ApiClient):
    """Expoe [BUG-15] / RN06: Revisao concluida nao pode ser editada nem voltar a rascunho."""
    create_res = api_client.create_revision(
        1,
        {
            "mileage": 60000,
            "date": TODAY_STR,
            "type": "preventiva",
            "oilChanged": False,
            "notes": "Concluida",
            "status": "completed",
        },
    )
    assert create_res.status in (200, 201)
    created = create_res.json()
    rev_id = created.get("data", created)["id"]

    revert_res = api_client.update_revision(
        rev_id,
        {
            "mileage": 61000,
            "date": TODAY_STR,
            "type": "preventiva",
            "oilChanged": False,
            "notes": "Tentativa de reverter",
            "status": "draft",
        },
    )
    assert revert_res.status in (400, 403, 409), (
        f"RN06 violada: revisao concluida permitiu edicao/reversao com status {revert_res.status}"
    )


@pytest.mark.revisions
@pytest.mark.api
@pytest.mark.bug
@pytest.mark.xfail(
    strict=True,
    reason="Expoe [BUG-15] (RN06): API permite editar campos de revisao concluida mesmo mantendo status completed.",
)
def test_bug15_rn06_completed_revision_cannot_be_edited_keeping_status(api_client: ApiClient):
    """Expoe [BUG-15] / RN06: Revisao concluida nao pode ter campos editados mesmo mantendo status completed."""
    create_res = api_client.create_revision(
        1,
        {
            "mileage": 60000,
            "date": TODAY_STR,
            "type": "preventiva",
            "oilChanged": False,
            "notes": "Original",
            "status": "completed",
        },
    )
    assert create_res.status in (200, 201)
    created = create_res.json()
    rev_id = created.get("data", created)["id"]

    edit_res = api_client.update_revision(
        rev_id,
        {
            "mileage": 65000,
            "date": TODAY_STR,
            "type": "corretiva",
            "oilChanged": False,
            "notes": "Editada apos conclusao",
            "status": "completed",
        },
    )
    assert edit_res.status in (400, 403, 409), (
        f"RN06 violada: revisao concluida permitiu edicao de campos com status {edit_res.status}"
    )


@pytest.mark.revisions
@pytest.mark.api
@pytest.mark.bug
@pytest.mark.xfail(
    strict=True,
    reason="Expoe [BUG-21] (RN06): Historico ordena por ordem reversa de insercao (LIFO) em vez de data da revisao.",
)
def test_bug21_rn06_history_ordered_most_recent_first(api_client: ApiClient):
    """RN06: Historico deve exibir as revisoes mais recentes primeiro mesmo inseridas fora de ordem."""
    for mileage, rev_date, note in [
        (12000, YESTERDAY_STR, "Intermediaria"),
        (15000, TODAY_STR, "Mais recente"),
        (10000, TWO_DAYS_AGO_STR, "Mais antiga"),
    ]:
        res = api_client.create_revision(
            2,
            {
                "mileage": mileage,
                "date": rev_date,
                "type": "preventiva",
                "oilChanged": False,
                "notes": note,
                "status": "completed",
            },
        )
        assert res.status in (200, 201)

    list_res = api_client.get_revisions(2)
    assert list_res.status == 200
    items = list_res.json().get("data", list_res.json())
    assert len(items) == 3
    dates = [item["date"] for item in items]
    assert dates == [TODAY_STR, YESTERDAY_STR, TWO_DAYS_AGO_STR]
