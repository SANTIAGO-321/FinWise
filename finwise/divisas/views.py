from django.shortcuts import render
from django.contrib.auth.decorators import login_required

# Tasas de cambio fijas (base: USD)
# Se actualizan manualmente. Para producción usar una API como exchangerate-api.com
TASAS_BASE_USD = {
    'USD': 1.0,
    'EUR': 0.92,
    'COP': 4100.0,
    'GBP': 0.79,
    'JPY': 149.50,
    'MXN': 17.15,
    'BRL': 4.97,
    'ARS': 877.0,
    'CLP': 920.0,
    'PEN': 3.72,
    'BOB': 6.91,
    'UYU': 38.5,
    'PYG': 7290.0,
    'VES': 36.5,
    'CAD': 1.36,
    'AUD': 1.53,
    'CHF': 0.90,
    'CNY': 7.24,
    'INR': 83.1,
    'KRW': 1325.0,
    'SGD': 1.34,
    'HKD': 7.82,
    'NOK': 10.55,
    'SEK': 10.42,
    'DKK': 6.88,
    'PLN': 3.98,
    'CZK': 22.8,
    'HUF': 355.0,
    'TRY': 32.0,
    'ZAR': 18.6,
    'AED': 3.67,
    'SAR': 3.75,
    'EGP': 30.9,
    'NGN': 1550.0,
    'ILS': 3.68,
    'THB': 35.1,
    'MYR': 4.72,
    'IDR': 15700.0,
    'PHP': 56.5,
    'VND': 24200.0,
    'NZD': 1.63,
}

NOMBRES_MONEDAS = {
    'USD': 'Dólar Estadounidense',
    'EUR': 'Euro',
    'COP': 'Peso Colombiano',
    'GBP': 'Libra Esterlina',
    'JPY': 'Yen Japonés',
    'MXN': 'Peso Mexicano',
    'BRL': 'Real Brasileño',
    'ARS': 'Peso Argentino',
    'CLP': 'Peso Chileno',
    'PEN': 'Sol Peruano',
    'BOB': 'Boliviano',
    'UYU': 'Peso Uruguayo',
    'PYG': 'Guaraní Paraguayo',
    'VES': 'Bolívar Venezolano',
    'CAD': 'Dólar Canadiense',
    'AUD': 'Dólar Australiano',
    'CHF': 'Franco Suizo',
    'CNY': 'Yuan Chino',
    'INR': 'Rupia India',
    'KRW': 'Won Surcoreano',
    'SGD': 'Dólar de Singapur',
    'HKD': 'Dólar de Hong Kong',
    'NOK': 'Corona Noruega',
    'SEK': 'Corona Sueca',
    'DKK': 'Corona Danesa',
    'PLN': 'Esloti Polaco',
    'CZK': 'Corona Checa',
    'HUF': 'Forinto Húngaro',
    'TRY': 'Lira Turca',
    'ZAR': 'Rand Sudafricano',
    'AED': 'Dírham Emiratí',
    'SAR': 'Riyal Saudí',
    'EGP': 'Libra Egipcia',
    'NGN': 'Naira Nigeriana',
    'ILS': 'Séquel Israelí',
    'THB': 'Baht Tailandés',
    'MYR': 'Ringgit Malayo',
    'IDR': 'Rupia Indonesia',
    'PHP': 'Peso Filipino',
    'VND': 'Dong Vietnamita',
    'NZD': 'Dólar Neozelandés',
}


def convertir(monto, de, a):
    """Convierte monto de moneda 'de' a moneda 'a' pasando por USD."""
    if de not in TASAS_BASE_USD or a not in TASAS_BASE_USD:
        return None
    monto_usd = monto / TASAS_BASE_USD[de]
    resultado = monto_usd * TASAS_BASE_USD[a]
    return round(resultado, 4)


@login_required
def convertidor_view(request):
    monedas = [(codigo, f"{codigo} - {nombre}") for codigo, nombre in sorted(NOMBRES_MONEDAS.items())]
    resultado = None
    error = None
    monto_ingresado = ''
    moneda_origen = 'COP'
    moneda_destino = 'USD'

    if request.method == 'POST':
        try:
            monto_ingresado = request.POST.get('monto', '')
            moneda_origen = request.POST.get('de', 'COP')
            moneda_destino = request.POST.get('a', 'USD')
            monto = float(monto_ingresado.replace(',', '.'))

            if monto <= 0:
                error = "El monto debe ser mayor a cero."
            else:
                valor_convertido = convertir(monto, moneda_origen, moneda_destino)
                tasa = convertir(1, moneda_origen, moneda_destino)
                resultado = {
                    'monto_original': monto,
                    'moneda_origen': moneda_origen,
                    'nombre_origen': NOMBRES_MONEDAS.get(moneda_origen, moneda_origen),
                    'moneda_destino': moneda_destino,
                    'nombre_destino': NOMBRES_MONEDAS.get(moneda_destino, moneda_destino),
                    'valor_convertido': valor_convertido,
                    'tasa': tasa,
                }
        except (ValueError, TypeError):
            error = "Por favor ingresa un monto numérico válido."

    return render(request, 'divisas.html', {
        'monedas': monedas,
        'resultado': resultado,
        'error': error,
        'monto_ingresado': monto_ingresado,
        'moneda_origen': moneda_origen,
        'moneda_destino': moneda_destino,
    })
