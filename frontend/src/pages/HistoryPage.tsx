import { useMemo } from 'react'
import { useQuery } from '@tanstack/react-query'
import { getValidationHistory } from '../services/api'
import type { ValidationHistoryItem } from '../types'

function HistoryPage() {
  const { data, isLoading, isError } = useQuery<ValidationHistoryItem[], Error>({
    queryKey: ['validationHistory'],
    queryFn: async () => {
      const response = await getValidationHistory()
      return response.data as ValidationHistoryItem[]
    },
    staleTime: 1000 * 60,
  })

  const content = useMemo(() => {
    if (isLoading) {
      return <div className="py-12 text-center text-slate-400">Loading history...</div>
    }

    if (isError || !data) {
      return <div className="py-12 text-center text-rose-300">Unable to load history.</div>
    }

    if (data.length === 0) {
      return <div className="py-12 text-center text-slate-400">No validation records yet.</div>
    }

    return (
      <div className="overflow-hidden rounded-3xl border border-slate-800 bg-slate-950/70">
        <div className="grid grid-cols-5 gap-4 border-b border-slate-800 bg-slate-900 px-6 py-4 text-slate-400 text-sm">
          <span>Document ID</span>
          <span>Summary</span>
          <span>Status</span>
          <span>Processed</span>
          <span>Confidence</span>
        </div>
        {data.map((item) => (
          <div key={`${item.document_id}-${item.processed_at}`} className="grid grid-cols-5 gap-4 px-6 py-4 text-sm text-slate-200">
            <span>#{item.document_id}</span>
            <span className="truncate text-slate-200">{item.summary}</span>
            <span className={`inline-flex items-center rounded-full px-3 py-1 text-xs font-semibold ${item.status === 'pass' ? 'bg-emerald-500/15 text-emerald-300' : 'bg-rose-500/15 text-rose-300'}`}>
              {item.status}
            </span>
            <span>{new Date(item.processed_at).toLocaleString()}</span>
            <span>{Math.round(item.confidence_score * 100)}%</span>
          </div>
        ))}
      </div>
    )
  }, [data, isError, isLoading])

  return (
    <div className="min-h-screen bg-slate-950 p-6 lg:p-10">
      <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-8 shadow-xl shadow-slate-950/20 backdrop-blur-xl">
        <h2 className="text-2xl font-semibold text-white">Validation History</h2>
        <p className="mt-2 text-slate-400">Track every term sheet review and audit result.</p>
        <div className="mt-8">{content}</div>
      </div>
    </div>
  )
}

export default HistoryPage
