import { useMemo } from 'react'
import { useSearchParams, Link } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { getValidationResult } from '../services/api'
import type { FieldValidation, ValidationResult } from '../types'

function ResultsPage() {
  const [searchParams] = useSearchParams()
  const documentId = Number(searchParams.get('documentId') ?? 0)

  const { data, isLoading, isError } = useQuery<ValidationResult, Error>({
    queryKey: ['validation', documentId],
    queryFn: async () => {
      const response = await getValidationResult(documentId)
      return response.data as ValidationResult
    },
    enabled: documentId > 0,
    staleTime: 1000 * 60,
  })

  const summary = useMemo(() => {
    if (!data) return null
    return `${data.summary} Confidence ${data.confidence_score * 100}%`
  }, [data])

  return (
    <div className="min-h-screen bg-slate-950 px-4 py-8 lg:px-8 lg:py-10">
      <div className="mx-auto max-w-6xl rounded-3xl border border-slate-800 bg-slate-900/80 p-8 shadow-2xl shadow-slate-950/40 backdrop-blur-xl">
        <div className="flex flex-col gap-4 md:flex-row md:items-center md:justify-between">
          <div>
            <p className="text-sm uppercase tracking-[0.35em] text-slate-500">Validation Results</p>
            <h1 className="mt-3 text-3xl font-semibold text-white">Document validation summary</h1>
            <p className="mt-2 max-w-2xl text-slate-400">Review field-level results and compare extracted values to the master expected values.</p>
          </div>
          <Link to="/upload" className="rounded-2xl bg-brand-500 px-5 py-3 text-sm font-semibold text-white transition hover:bg-brand-400">
            Validate another document
          </Link>
        </div>

        {isLoading ? (
          <div className="mt-8 rounded-3xl border border-slate-800 bg-slate-950/70 p-10 text-center text-slate-400">Loading validation details…</div>
        ) : isError || !data ? (
          <div className="mt-8 rounded-3xl border border-rose-500/20 bg-rose-500/5 p-10 text-center text-rose-200">Unable to load validation results. Please retry.</div>
        ) : (
          <div className="mt-8 grid gap-6 lg:grid-cols-[1.1fr_0.9fr]">
            <div className="space-y-6">
              <div className="rounded-3xl border border-slate-800 bg-slate-950/70 p-6">
                <div className="flex items-center justify-between gap-4">
                  <div>
                    <p className="text-sm uppercase tracking-[0.35em] text-slate-500">Overall Status</p>
                    <h2 className="mt-2 text-2xl font-semibold text-white">{data.overall_status.toUpperCase()}</h2>
                  </div>
                  <span className={`rounded-full px-4 py-2 text-sm font-semibold ${data.overall_status === 'pass' ? 'bg-emerald-500/15 text-emerald-300' : 'bg-rose-500/15 text-rose-300'}`}>
                    {data.overall_status}
                  </span>
                </div>
                <p className="mt-4 text-slate-400">{summary}</p>
                <div className="mt-6 grid gap-4 sm:grid-cols-3">
                  <div className="rounded-3xl bg-slate-900 p-4">
                    <p className="text-sm text-slate-400">Fields validated</p>
                    <p className="mt-2 text-2xl font-semibold text-white">{data.fields.length}</p>
                  </div>
                  <div className="rounded-3xl bg-slate-900 p-4">
                    <p className="text-sm text-slate-400">Confidence</p>
                    <p className="mt-2 text-2xl font-semibold text-white">{data.confidence_score * 100}%</p>
                  </div>
                  <div className="rounded-3xl bg-slate-900 p-4">
                    <p className="text-sm text-slate-400">Processed at</p>
                    <p className="mt-2 text-2xl font-semibold text-white">{new Date(data.created_at).toLocaleString()}</p>
                  </div>
                </div>
              </div>

              <div className="rounded-3xl border border-slate-800 bg-slate-950/70 p-6">
                <h3 className="text-lg font-semibold text-white">Extracted JSON</h3>
                <pre className="mt-4 max-h-72 overflow-auto rounded-3xl bg-slate-900 p-4 text-sm text-slate-200">
                  {JSON.stringify(data.fields, null, 2)}
                </pre>
              </div>
            </div>

            <div className="space-y-6">
              <div className="rounded-3xl border border-slate-800 bg-slate-950/70 p-6">
                <h3 className="text-lg font-semibold text-white">Field validation table</h3>
                <div className="mt-5 overflow-hidden rounded-3xl border border-slate-800">
                  <table className="min-w-full text-left text-sm text-slate-300">
                    <thead className="bg-slate-900 text-slate-400">
                      <tr>
                        <th className="px-4 py-3">Field</th>
                        <th className="px-4 py-3">Expected</th>
                        <th className="px-4 py-3">Extracted</th>
                        <th className="px-4 py-3">Status</th>
                        <th className="px-4 py-3">Confidence</th>
                      </tr>
                    </thead>
                    <tbody>
                      {data.fields.map((item) => (
                        <tr key={item.field} className="border-t border-slate-800">
                          <td className="px-4 py-4 font-medium text-slate-100">{item.field}</td>
                          <td className="px-4 py-4 text-slate-300">{String(item.expected_value)}</td>
                          <td className="px-4 py-4 text-slate-300">{String(item.extracted_value)}</td>
                          <td className="px-4 py-4">
                            <span className={`inline-flex rounded-full px-3 py-1 text-xs font-semibold ${item.status === 'pass' ? 'bg-emerald-500/15 text-emerald-300' : 'bg-rose-500/15 text-rose-300'}`}>
                              {item.status}
                            </span>
                          </td>
                          <td className="px-4 py-4 text-slate-300">{Math.round(item.confidence * 100)}%</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

export default ResultsPage
