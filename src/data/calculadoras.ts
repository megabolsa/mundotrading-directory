export interface CalculadoraItem {
  slug: string;
  titulo: string;
  tituloCorto: string;
  categoria: 'Inversión y Ahorro' | 'Inmobiliario y Deuda' | 'Sueldos e IRPF';
  descripcion: string;
  metaDescription: string;
  badge?: string;
}

export const CALCULADORAS: CalculadoraItem[] = [
  {
    slug: 'interes-compuesto',
    titulo: 'Calculadora de Interés Compuesto',
    tituloCorto: 'Interés Compuesto',
    categoria: 'Inversión y Ahorro',
    descripcion: 'Simula el crecimiento de tu capital a largo plazo con aportaciones periódicas y reinversión de beneficios.',
    metaDescription: 'Calculadora de interés compuesto online gratis. Simula aportaciones mensuales, rentabilidad anual y el efecto bola de nieve en tus inversiones.',
    badge: 'Popular'
  },
  {
    slug: 'jubilacion-retiro',
    titulo: 'Calculadora de Jubilación o Retiro',
    tituloCorto: 'Jubilación y Retiro',
    categoria: 'Inversión y Ahorro',
    descripcion: 'Calcula cuánto capital necesitas acumular para retirarte y qué ahorro mensual requiere tu objetivo.',
    metaDescription: 'Calculadora de jubilación y libertad financiera. Descubre cuánto dinero necesitas ahorrar al mes para complementar tu pensión.'
  },
  {
    slug: 'inflacion-poder-adquisitivo',
    titulo: 'Calculadora de Inflación y Poder Adquisitivo',
    tituloCorto: 'Inflación',
    categoria: 'Inversión y Ahorro',
    descripcion: 'Comprueba cuánto valor pierde tu dinero con el paso de los años según la tasa de inflación anual.',
    metaDescription: 'Calculadora de inflación y poder adquisitivo. Calcula cuánto valdrán tus ahorros en el futuro descontando el IPC.'
  },
  {
    slug: 'van-tir',
    titulo: 'Calculadora de VAN y TIR',
    tituloCorto: 'VAN y TIR',
    categoria: 'Inversión y Ahorro',
    descripcion: 'Evalúa la viabilidad de cualquier inversión calculando el Valor Actual Neto y la Tasa Interna de Retorno.',
    metaDescription: 'Calculadora online de VAN (Valor Actual Neto) y TIR (Tasa Interna de Retorno) con flujos de caja anuales para analizar inversiones.'
  },
  {
    slug: 'fondo-emergencia',
    titulo: 'Calculadora de Fondo de Emergencia',
    tituloCorto: 'Fondo de Emergencia',
    categoria: 'Inversión y Ahorro',
    descripcion: 'Determina el colchón financiero ideal según tus gastos fijos mensuales y tu estabilidad laboral.',
    metaDescription: 'Calculadora de fondo de emergencia personal. Calcula cuántos meses de gastos debes tener cubiertos y cuánto ahorrar cada mes.'
  },
  {
    slug: 'hipotecas-prestamos',
    titulo: 'Calculadora de Hipotecas y Préstamos',
    tituloCorto: 'Hipotecas y Préstamos',
    categoria: 'Inmobiliario y Deuda',
    descripcion: 'Calcula la cuota mensual, el total de intereses pagados y el cuadro de amortización francés.',
    metaDescription: 'Simulador de hipotecas y préstamos personales. Calcula tu cuota mensual, intereses totales y tabla de amortización.'
  },
  {
    slug: 'eliminacion-deudas',
    titulo: 'Calculadora de Eliminación de Deudas',
    tituloCorto: 'Eliminación de Deudas',
    categoria: 'Inmobiliario y Deuda',
    descripcion: 'Compara los métodos Bola de Nieve y Avalancha para liquidar tarjetas y préstamos antes de tiempo.',
    metaDescription: 'Calculadora para salir de deudas rápido. Compara el método bola de nieve vs avalancha y ahorra miles de euros en intereses.'
  },
  {
    slug: 'rentabilidad-alquiler',
    titulo: 'Calculadora de Rentabilidad del Alquiler (Bruta y Neta)',
    tituloCorto: 'Rentabilidad Alquiler',
    categoria: 'Inmobiliario y Deuda',
    descripcion: 'Calcula la rentabilidad bruta, neta y el cashflow real de un inmueble descontando IBI, comunidad, seguro e ITP.',
    metaDescription: 'Calculadora de rentabilidad de alquiler bruta y neta en España. Incluye gastos de compra, IBI, comunidad, seguros y vacancia.'
  },
  {
    slug: 'sueldo-neto',
    titulo: 'Calculadora de Sueldo Neto y Retenciones',
    tituloCorto: 'Sueldo Neto',
    categoria: 'Sueldos e IRPF',
    descripcion: 'Convierte tu salario bruto anual en sueldo neto mensual en 12 o 14 pagas con cotizaciones a la Seguridad Social.',
    metaDescription: 'Calculadora de sueldo neto anual y mensual en España. Calcula retenciones de IRPF, Seguridad Social y paga extra.'
  },
  {
    slug: 'irpf-espana',
    titulo: 'Calculadora de IRPF en España (Régimen Común)',
    tituloCorto: 'IRPF España',
    categoria: 'Sueldos e IRPF',
    descripcion: 'Calcula tu cuota íntegra, tipo marginal y tipo efectivo de IRPF aplicando los tramos estatales y autonómicos.',
    metaDescription: 'Calculadora de IRPF en España por tramos. Conoce tu tipo efectivo, retención real y salario neto tras impuestos.'
  },
  {
    slug: 'irpf-pais-vasco',
    titulo: 'Calculadora de IRPF en País Vasco',
    tituloCorto: 'IRPF País Vasco',
    categoria: 'Sueldos e IRPF',
    descripcion: 'Simulador específico con la tarifa foral de Bizkaia, Gipuzkoa y Álava y sus deducciones propias.',
    metaDescription: 'Calculadora de IRPF en País Vasco (Bizkaia, Gipuzkoa y Álava). Calcula tu sueldo neto con los tramos forales vascos.'
  },
  {
    slug: 'irpf-navarra',
    titulo: 'Calculadora de IRPF en Navarra',
    tituloCorto: 'IRPF Navarra',
    categoria: 'Sueldos e IRPF',
    descripcion: 'Calcula tu tributación y salario neto según la escala autonómica foral de la Hacienda Foral de Navarra.',
    metaDescription: 'Calculadora de IRPF en Navarra. Simula tu retención y salario neto aplicando los tramos de la Hacienda Foral de Navarra.'
  },
  {
    slug: 'comparativa-irpf',
    titulo: 'Comparativa IRPF: España vs País Vasco vs Navarra',
    tituloCorto: 'Comparativa IRPF',
    categoria: 'Sueldos e IRPF',
    descripcion: 'Introduce un mismo salario bruto y compara al instante cuánto cobras neto en Régimen Común, País Vasco y Navarra.',
    metaDescription: 'Comparador simultáneo de IRPF y sueldo neto entre España (régimen común), País Vasco y Navarra con el mismo salario bruto.',
    badge: 'Comparador'
  }
];
