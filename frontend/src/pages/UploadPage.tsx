import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { UploadCloud, Loader2 } from 'lucide-react'
import { uploadDocument } from '../services/api'
import type { DocumentProcessResponse } from '../types'

function UploadPage() {
  const navigate = useNavigate()
  const [selectedFile, setSelectedFile] = useState<File | null>(null)
  const [isUploading, setIsUploading] = useState(false)
  const [progress, setProgress] = useState(0)
  const [error, setError] = useState<string | null>(null)

  const handleFileChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0]
    setError(null)
    if (file) {
      setSelectedFile(file)
    }
  }

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault()
    if (!selectedFile) {
      setError('Please select a supported document file.')
      return
    }

    setIsUploading(true)
    setProgress(0)
    setError(null)

    try {
      const formData = new FormData()
      formData.append('file', selectedFile)

      const response = await uploadDocument(formData, (event) => {
        if (event.total) {
          setProgress(Math.round((event.loaded / event.total) * 100))
        }
      })

      const data = response.data as DocumentProcessResponse
      navigate(`/results?documentId=${data.id}`)
    } catch (err) {
      setError('Upload failed. Please try again or contact support.')
    } finally {
      setIsUploading(false)
    }
  }

  return (
    <div className="min-h-screen bg-slate-950 px-4 py-8 lg:px-8 lg:py-10">
      <form onSubmit={handleSubmit} className="mx-auto max-w-4xl rounded-3xl border border-slate-800 bg-slate-900/80 p-8 shadow-2xl shadow-slate-950/40 backdrop-blur-xl">
        <div className="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
          <div>
            <p className="text-sm uppercase tracking-[0.35em] text-slate-500">Document Upload</p>
            <h1 className="mt-3 text-3xl font-semibold text-white">Validate Term Sheets Instantly</h1>
            <p className="mt-2 max-w-2xl text-slate-400">Upload an agreement, scanned PDF, or image file and let the system compare it to your master sheet.</p>
          </div>
          <button
            type="submit"
            disabled={isUploading}
            className="inline-flex items-center justify-center gap-2 rounded-2xl bg-brand-500 px-6 py-3 text-sm font-semibold text-white transition hover:bg-brand-400 disabled:cursor-not-allowed disabled:bg-slate-700"
          >
            {isUploading ? <Loader2 className="h-4 w-4 animate-spin" /> : <UploadCloud className="h-4 w-4" />}
            {isUploading ? 'Uploading...' : 'Start Validation'}
          </button>
        </div>

        <div className="mt-8 rounded-3xl border-2 border-dashed border-slate-700 bg-slate-950/70 p-10 text-center transition hover:border-brand-400">
          <div className="mx-auto flex h-20 w-20 items-center justify-center rounded-3xl bg-slate-900 text-brand-400">
            <UploadCloud className="h-10 w-10" />
          </div>
          <p className="mt-6 text-lg font-semibold text-white">Drag & drop a file or click to browse</p>
          <p className="mt-2 text-sm text-slate-400">Accepted formats: PDF, DOCX, PNG, JPG, TIFF</p>
          <input className="mt-6 w-full cursor-pointer rounded-3xl border border-slate-800 bg-slate-950/70 px-4 py-3 text-slate-100 outline-none" type="file" accept=".pdf,.docx,.png,.jpg,.jpeg,.tiff" onChange={handleFileChange} />
        </div>

        {selectedFile ? (
          <div className="mt-6 rounded-3xl border border-slate-800 bg-slate-900/80 px-5 py-4 text-slate-200">
            <p className="font-medium text-white">Selected file</p>
            <p className="mt-2 text-sm text-slate-400">{selectedFile.name}</p>
          </div>
        ) : null}

        {isUploading ? (
          <div className="mt-6 rounded-3xl bg-slate-950/70 p-4">
            <div className="mb-2 flex items-center justify-between text-sm text-slate-400">
              <span>Upload progress</span>
              <span>{progress}%</span>
            </div>
            <div className="h-3 overflow-hidden rounded-full bg-slate-800">
              <div className="h-full rounded-full bg-brand-500" style={{ width: `${progress}%` }} />
            </div>
          </div>
        ) : null}

        {error ? <p className="mt-6 text-sm text-rose-400">{error}</p> : null}
      </form>
    </div>
  )
}

export default UploadPage
