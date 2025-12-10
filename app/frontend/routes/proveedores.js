import express from "express";
import fetch from "node-fetch";

const router = express.Router();
const BASE = "http://backend:8900/proveedores";

// GET todos
router.get("/todos", async (req, res) => {
  try {
    const r = await fetch(`${BASE}/todos`);
    res.json(await r.json());
  } catch {
    res.json({ error: true });
  }
});

// GET consultar por id
router.get("/consultar/:id", async (req, res) => {
  try {
    const r = await fetch(`${BASE}/consultar/${req.params.id}`);
    res.json(await r.json());
  } catch {
    res.json({ error: true });
  }
});

// POST crear
router.post("/crear", async (req, res) => {
  try {
    const r = await fetch(`${BASE}/crear`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(req.body)
    });
    res.json(await r.json());
  } catch {
    res.json({ error: true });
  }
});

// PUT actualizar
router.put("/actualizar/:id", async (req, res) => {
  try {
    const r = await fetch(`${BASE}/actualizar/${req.params.id}`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(req.body)
    });
    res.json(await r.json());
  } catch {
    res.json({ error: true });
  }
});

// DELETE eliminar
router.delete("/eliminar/:id", async (req, res) => {
  try {
    const r = await fetch(`${BASE}/eliminar/${req.params.id}`, {
      method: "DELETE"
    });
    res.json(await r.json());
  } catch {
    res.json({ error: true });
  }
});

export default router;
