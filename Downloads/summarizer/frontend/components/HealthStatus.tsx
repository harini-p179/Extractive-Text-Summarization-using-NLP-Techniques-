type HealthStatusProps = {
  status: string;
};

export default function HealthStatus({ status }: HealthStatusProps) {
  const isHealthy = status === "ok";

  return (
    <div className="rounded-lg border border-zinc-200 bg-zinc-50 p-6 dark:border-zinc-800 dark:bg-zinc-900">
      <h2 className="mb-2 text-sm font-medium uppercase tracking-wide text-zinc-500 dark:text-zinc-400">
        Backend Health
      </h2>
      <div className="flex items-center gap-3">
        <span
          className={`inline-block h-3 w-3 rounded-full ${
            isHealthy ? "bg-emerald-500" : "bg-red-500"
          }`}
          aria-hidden="true"
        />
        <p className="text-lg font-semibold text-zinc-900 dark:text-zinc-50">
          status: {status}
        </p>
      </div>
      <p className="mt-2 text-sm text-zinc-600 dark:text-zinc-400">
        Live response from GET /api/health
      </p>
    </div>
  );
}
