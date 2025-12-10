import express from "express";
import fetch from "node-fetch";

const router = express.Router();
const BASE = "http://backend:8900/ingredientes";

router.get("/todos", async (req, res) => {
  try {
    const r = await fetch(`${BASE}/todos`);
    res.json(await r.json());
  } catch {
    res.json({ error: true });
  }
});

router.get("/consultar/:id", async (req, res) => {
  try {
    const r = await fetch(`${BASE}/consultar/${req.params.id}`);
    const j = await r.json();
    res.json(j);
  } catch {
    res.json({ error: true });
  }
});

export default router;