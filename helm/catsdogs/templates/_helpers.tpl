{{- define "catsdogs.fullname" -}}
{{- printf "%s-catsdogs" .Release.Name | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "catsdogs.labels" -}}
app.kubernetes.io/name: catsdogs
app.kubernetes.io/instance: {{ .Release.Name }}
app.kubernetes.io/version: {{ .Chart.AppVersion | quote }}
helm.sh/chart: {{ printf "%s-%s" .Chart.Name .Chart.Version }}
{{- end -}}

{{- define "catsdogs.selector" -}}
app.kubernetes.io/name: catsdogs
app.kubernetes.io/instance: {{ .Release.Name }}
{{- end -}}
