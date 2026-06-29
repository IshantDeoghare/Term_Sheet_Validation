import { Area, AreaChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis, PieChart, Pie, Cell, Legend } from 'recharts'
import { Bell, FileText, ShieldCheck, TrendingUp } from 'lucide-react'

const trendData = [
  { name: 'Jan', validations: 32, passed: 28, failed: 4 },
  { name: 'Feb', validations: 40, passed: 34, failed: 6 },
  { name: 'Mar', validations: 52, passed: 45, failed: 7 },
  { name: 'Apr', validations: 49, passed: 44, failed: 5 },
  { name: 'May', validations: 61, passed: 55, failed: 6 },
  { name: 'Jun', validations: 74, passed: 63, failed: 11 },
]

const pieData = [
  { name: 'Passed', value: 78 },
  { name: 'Failed', value: 22 },
]

const colors = ['#34d399', '#fb7185']

function DashboardPage() {
  return (
    <div className="min-h-[calc(100vh-64px)] bg-slate-950">
      <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-8 shadow-xl shadow-slate-950/20 backdrop-blur-xl">
        <div className="flex flex-col gap-4 md:flex-row md:items-center md:justify-between">
          <div>
            <p className="text-sm uppercase tracking-[0.35em] text-slate-500">Validation Insights</p>
            <h1 className="mt-3 text-3xl font-semibold text-white">Enterprise dashboard</h1>
            <p className="mt-2 max-w-2xl text-slate-400">Monitor term sheet uploads, validation health, and processing metrics in one premium view.</p>
          </div>
          <button className="inline-flex items-center gap-2 rounded-2xl bg-brand-500 px-5 py-3 text-sm font-semibold text-white transition hover:bg-brand-400">
            <Bell className="h-4 w-4" /> Alerts
          </button>
        </div>

        <div className="mt-8 grid gap-5 lg:grid-cols-4">
          {[
            { label: 'Total documents', value: '214', icon: FileText },
            { label: 'Validated today', value: '52', icon: TrendingUp },
            { label: 'Passed', value: '182', icon: ShieldCheck },
            { label: 'Failed', value: '32', icon: Bell },
          ].map((item) => (
            <div key={item.label} className="rounded-3xl border border-slate-800 bg-slate-950/70 p-6 shadow-lg shadow-slate-950/10 transition hover:-translate-y-0.5">
              <div className="flex items-center justify-between text-slate-300">
                <span className="text-sm uppercase tracking-[0.25em] text-slate-400">{item.label}</span>
                <item.icon className="h-6 w-6 text-brand-400" />
              </div>
              <p className="mt-6 text-4xl font-semibold text-white">{item.value}</p>
            </div>
          ))}
        </div>

        <div className="mt-8 grid gap-6 xl:grid-cols-[1.2fr_0.8fr]">
          <div className="rounded-3xl border border-slate-800 bg-slate-950/70 p-6">
            <div className="flex items-center justify-between">
              <div>
                <h2 className="text-xl font-semibold text-white">Monthly validation trend</h2>
                <p className="mt-2 text-slate-400">Validation volume and quality by month.</p>
              </div>
            </div>
            <div className="mt-6 h-72">
              <ResponsiveContainer width="100%" height="100%">
                <AreaChart data={trendData} margin={{ top: 10, right: 20, left: -10, bottom: 0 }}>
                  <defs>
                    <linearGradient id="passGradient" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="5%" stopColor="#34d399" stopOpacity={0.75} />
                      <stop offset="95%" stopColor="#34d399" stopOpacity={0.05} />
                    </linearGradient>
                  </defs>
                  <CartesianGrid stroke="#334155" strokeDasharray="3 3" />
                  <XAxis dataKey="name" tick={{ fill: '#cbd5e1' }} axisLine={false} tickLine={false} />
                  <YAxis tick={{ fill: '#cbd5e1' }} axisLine={false} tickLine={false} />
                  <Tooltip contentStyle={{ backgroundColor: '#0f172a', border: '1px solid #334155' }} />
                  <Area type="monotone" dataKey="validations" stroke="#60a5fa" fillOpacity={1} fill="url(#passGradient)" />
                </AreaChart>
              </ResponsiveContainer>
            </div>
          </div>
          <div className="rounded-3xl border border-slate-800 bg-slate-950/70 p-6">
            <h2 className="text-xl font-semibold text-white">Pass / fail distribution</h2>
            <p className="mt-2 text-slate-400">Snapshot of the latest validation outcomes.</p>
            <div className="mt-8 h-72">
              <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                  <Pie data={pieData} dataKey="value" nameKey="name" innerRadius={58} outerRadius={100} paddingAngle={4}>
                    {pieData.map((entry, index) => (
                      <Cell key={entry.name} fill={colors[index % colors.length]} />
                    ))}
                  </Pie>
                  <Legend verticalAlign="bottom" wrapperStyle={{ color: '#cbd5e1' }} />
                </PieChart>
              </ResponsiveContainer>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default DashboardPage
