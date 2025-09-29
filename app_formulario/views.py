from django.shortcuts import render
from .forms import DocumentoForm

def subir_documento(request):
    if request.method == 'POST':
        form = DocumentoForm(request.POST, request.FILES)
        if form.is_valid():
            # Guardar los archivos en carpeta media
            archivo_pdf = form.cleaned_data['archivo_pdf']
            imagen = form.cleaned_data['imagen']

            with open(f'media/{archivo_pdf.name}', 'wb+') as destino:
                for chunk in archivo_pdf.chunks():
                    destino.write(chunk)

            with open(f'media/{imagen.name}', 'wb+') as destino:
                for chunk in imagen.chunks():
                    destino.write(chunk)

            return render(request, 'app_formulario/exito.html')  # Página de éxito

        else:
            # Si hay errores, se muestran en la misma página
            return render(request, 'app_formulario/subir.html', {'form': form})
    else:
        form = DocumentoForm()
    return render(request, 'app_formulario/subir.html', {'form': form})
