from django import forms

class DocumentoForm(forms.Form):
    nombre = forms.CharField(max_length=100)
    correo = forms.EmailField()
    archivo_pdf = forms.FileField(label="Solicitud en PDF")
    imagen = forms.ImageField(label="Imagen del solicitante")

    def clean_archivo_pdf(self):
        archivo = self.cleaned_data.get('archivo_pdf', False)
        if archivo:
            if not archivo.name.lower().endswith('.pdf'):
                raise forms.ValidationError("Solo se permiten archivos .pdf")
            return archivo
        else:
            raise forms.ValidationError("No se subió ningún archivo PDF")

    def clean_imagen(self):
        imagen = self.cleaned_data.get('imagen', False)
        if imagen:
            if not imagen.content_type.startswith('image'):
                raise forms.ValidationError("Solo se permiten archivos de imagen")
            return imagen
        else:
            raise forms.ValidationError("No se subió ninguna imagen")
