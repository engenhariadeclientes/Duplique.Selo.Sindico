function doPost(e) {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
  var dados = JSON.parse(e.postData.contents);
  var campos = ["nome", "email", "telefone", "cidade", "estado", "perfil", "qtdCondominios", "qtdUnidades",
    "jaCliente", "tipoCobranca", "taxaMedia", "inadimplencia", "impactoMensal", "impactoAnual"];

  sheet.appendRow([new Date()].concat(campos.map(function (campo) {
    var v = dados[campo];
    if (v === undefined || v === null) return "";
    // impede que um texto digitado no formulário vire fórmula na planilha
    return typeof v === "string" && /^[=+\-@]/.test(v) ? "'" + v : v;
  })));

  return ContentService
    .createTextOutput(JSON.stringify({ ok: true }))
    .setMimeType(ContentService.MimeType.JSON);
}
