// El navegador solo habla con Nginx (mismo origen).
// Nginx reenvía /api/ y /health al servicio "api" por la red interna de Docker.
const estado = document.getElementById("estado-api");
const tabla = document.getElementById("tabla");
const filtro = document.getElementById("filtro");
const resumen = document.getElementById("resumen");

async function comprobarEstado() {
  try {
    const r = await fetch("/health");
    const d = await r.json();
    estado.textContent = `API operativa (${d.servicio}, entorno: ${d.entorno})`;
    estado.className = "badge ok";
  } catch (e) {
    estado.textContent = "API no disponible";
    estado.className = "badge error";
  }
}

async function cargarDocumentos(categoria = "") {
  const url = categoria ? `/api/documentos?categoria=${encodeURIComponent(categoria)}` : "/api/documentos";
  try {
    const r = await fetch(url);
    const d = await r.json();
    if (filtro.options.length === 1) {
      d.categorias.forEach(c => filtro.add(new Option(c, c)));
    }
    tabla.innerHTML = "";
    d.documentos.forEach(doc => {
      const fila = tabla.insertRow();
      [doc.id, doc.titulo, doc.categoria, doc.version, doc.estado].forEach(v => {
        fila.insertCell().textContent = v;
      });
    });
    resumen.textContent = `${d.total} documento(s) obtenidos desde la API.`;
  } catch (e) {
    resumen.textContent = "No fue posible obtener los documentos desde la API.";
  }
}

filtro.addEventListener("change", () => cargarDocumentos(filtro.value));
comprobarEstado();
cargarDocumentos();
