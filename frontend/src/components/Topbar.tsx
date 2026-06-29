import { Search, Bell, UserCircle2 } from 'lucide-react'

function Topbar() {
  return (
    <div className="flex flex-col gap-4 rounded-3xl border border-slate-800 bg-slate-900/80 p-5 shadow-xl shadow-slate-950/10 md:flex-row md:items-center md:justify-between">
      <div className="flex flex-1 items-center gap-4">
        <div className="relative flex-1">
          <Search className="absolute left-4 top-1/2 h-4 w-4 -translate-y-1/2 text-slate-500" />
          <input
            className="w-full rounded-2xl border border-slate-800 bg-slate-950/70 py-3 pl-11 pr-4 text-slate-100 outline-none transition focus:border-brand-500"
            placeholder="Search validations, documents, counterparties"
          />
        </div>
        <div className="rounded-2xl bg-slate-950/70 px-4 py-3 text-sm text-slate-300">Enterprise Mode</div>
      </div>
      <div className="flex items-center gap-4">
        <button className="rounded-2xl bg-slate-950/70 px-4 py-3 text-slate-300 transition hover:bg-slate-900">
          <Bell className="h-5 w-5" />
        </button>
        <button className="inline-flex items-center gap-3 rounded-3xl bg-slate-950/70 px-4 py-3 text-sm text-slate-100 transition hover:bg-slate-900">
          <UserCircle2 className="h-5 w-5" />
          Olivia Thomas
        </button>
      </div>
    </div>
  )
}

export default Topbar
