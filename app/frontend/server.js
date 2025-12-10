import express from "express";
import path from "path";
import { fileURLToPath } from "url";

import clientes from "./routes/clientes.js";
import proveedores from "./routes/proveedores.js";
import ingredientes from "./routes/ingredientes.js";
import pasteles from "./routes/pasteles.js";
import recetas from "./routes/recetas.js";
import ventas from "./routes/ventas.js";

const app = express();
const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

app.use(express.json());

// Ruta para servir el index.html
app.get("/", (req, res) => {
    res.sendFile(path.join(__dirname, "index.html"));
});

// Rutas API
app.use("/clientes", clientes);
app.use("/proveedores", proveedores);
app.use("/ingredientes", ingredientes);
app.use("/pasteles", pasteles);
app.use("/recetas", recetas);
app.use("/ventas", ventas);

const PORT = 9800;
app.listen(PORT, () => {
    console.log(`Frontend escuchando en http://localhost:${PORT}`);
});
