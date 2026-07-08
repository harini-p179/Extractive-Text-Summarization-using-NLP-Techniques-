import HealthStatus from "@/components/HealthStatus";
import { fetchHealth } from "@/lib/api";

export default async function Home() {
  let healthStatus: string | null = null;
  let error: string | null = null;

  try {
    const data = await fetchHealth();
    healthStatus = data.status;
  } catch (err) {
    error = err instanceof Error ? err.message : "Failed to reach backend";
  }

  return (
    <div className="flex min-h-full flex-col items-center justify-center bg-zinc-50 px-6 py-16 dark:bg-black">
      <main className="w-full max-w-lg space-y-8">
        <div className="space-y-2 text-center">
          <h1 className="text-3xl font-semibold tracking-tight text-zinc-900 dark:text-zinc-50">
            Extractive Text Summarizer
          </h1>
          <p className="text-zinc-600 dark:text-zinc-400">
            Stage 1 — project scaffolding with live backend health check
          </p>
        </div>

        {healthStatus !== null ? (
          <HealthStatus status={healthStatus} />
        ) : (
          <div className="rounded-lg border border-red-200 bg-red-50 p-6 dark:border-red-900 dark:bg-red-950">
            <h2 className="mb-2 text-sm font-medium uppercase tracking-wide text-red-600 dark:text-red-400">
              Backend Unavailable
            </h2>
            <p className="text-red-800 dark:text-red-200">{error}</p>
          </div>
        )}
      </main>
    </div>
  );
}
