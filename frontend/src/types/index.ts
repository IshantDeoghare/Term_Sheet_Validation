export interface DocumentMetadata {
  id: number
  file_name: string
  file_type: string
  status: string
  uploaded_at: string
}

export interface FieldValidation {
  field: string
  expected_value: string | null
  extracted_value: string | null
  status: string
  confidence: number
}

export interface ValidationResult {
  document_id: number
  overall_status: string
  summary: string
  confidence_score: number
  processing_time_seconds: number
  fields: FieldValidation[]
  created_at: string
}

export interface ValidationHistoryItem {
  document_id: number
  summary: string
  status: string
  confidence_score: number
  processed_at: string
}

export interface DocumentProcessResponse {
  id: number
  file_name: string
  file_type: string
  status: string
  extracted_text: string
  extracted_json: Record<string, any>
  validation_result: ValidationResult
  processed_at: string
}
