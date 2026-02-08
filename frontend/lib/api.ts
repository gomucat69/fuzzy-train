export const API = process.env.NEXT_PUBLIC_API;

export async function askCase(caseId: number, q: string) {
  const res = await fetch(`${API}/cases/${caseId}/ask?q=${q}`);
  return res.json();
}
