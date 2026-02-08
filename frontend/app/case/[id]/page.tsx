"use client";
import { useState } from "react";
import { askCase } from "@/lib/api";

export default function Case({ params }: any) {
  const [q, setQ] = useState("");
  const [a, setA] = useState("");

  return (
    <div>
      <h2>Case {params.id}</h2>
      <input onChange={e => setQ(e.target.value)} />
      <button onClick={async () => {
        const r = await askCase(params.id, q);
        setA(r.answer);
      }}>
        Ask AI
      </button>
      <p>{a}</p>
    </div>
  );
}
