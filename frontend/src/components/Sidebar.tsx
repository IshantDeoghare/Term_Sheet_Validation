import { NavLink } from 'react-router-dom'
import { Home, Upload, FileText, Clock3, Settings, ShieldCheck } from 'lucide-react'

const navigation = [
  { name: 'Dashboard', href: '/dashboard', icon: Home },
  { name: 'Upload', href: '/upload', icon: Upload },
  { name: 'Results', href: '/results', icon: FileText },
  { name: 'History', href: '/history', icon: Clock3 },
  { name: 'Settings', href: '/settings', icon: Settings },
]

function Sidebar() {
  return (
    <aside className="hidden w-80 shrink-0 flex-col gap-6 border-r border-slate-800 bg-slate-950/95 p-6 text-slate-300 lg:flex">
      <div className="flex items-center gap-3">
        <div className="flex h-12 w-12 items-center justify-center rounded-3xl bg-brand-500 text-white shadow-xl shadow-brand-500/20">
          <ShieldCheck className="h-6 w-6" />
        </div>
        <div>
          <p className="text-sm uppercase tracking-[0.35em] text-slate-500">Term Validation</p>
          <h1 className="text-xl font-semibold text-white">AI Sheet Hub</h1>
        </div>
      </div>
      <nav className="flex flex-col gap-2">
        {navigation.map((item) => (
          <NavLink
            key={item.name}
            to={item.href}
            className={({ isActive }) =>
              `flex items-center gap-3 rounded-3xl px-4 py-3 text-sm font-medium transition ${
                isActive ? 'bg-slate-900 text-white shadow-lg shadow-slate-950/20' : 'text-slate-400 hover:bg-slate-900 hover:text-white'
              }`
            }
          >
            <item.icon className="h-5 w-5" />
            {item.name}
          </NavLink>
        ))}
      </nav>
    </aside>
  )
}

export default Sidebar
