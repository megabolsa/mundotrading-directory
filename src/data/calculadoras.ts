export type CalculadoraCategoria =
  | 'Inversión y Ahorro'
  | 'Jubilación y Pensiones'
  | 'Banca y Pagos'
  | 'Inmobiliario y Deuda'
  | 'Sueldos, Laboral e IRPF';

export const CATEGORIAS_CALCULADORAS: CalculadoraCategoria[] = [
  'Inversión y Ahorro',
  'Jubilación y Pensiones',
  'Banca y Pagos',
  'Inmobiliario y Deuda',
  'Sueldos, Laboral e IRPF'
];

export interface CalculadoraItem {
  slug: string;
  titulo: string;
  tituloCorto: string;
  categoria: CalculadoraCategoria;
  descripcion: string;
  metaDescription: string;
  badge?: string;
}

export const CALCULADORAS: CalculadoraItem[] = [
  // Inversión y Ahorro (8)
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
    slug: 'interes-simple',
    titulo: 'Calculadora de Interés Simple',
    tituloCorto: 'Interés Simple',
    categoria: 'Inversión y Ahorro',
    descripcion: 'Calcula los intereses generados y el capital final sin reinversión de beneficios según plazo y tipo anual.',
    metaDescription: 'Calculadora de interés simple online gratis. Obtén intereses, capital final y fórmula paso a paso en días, meses o años.'
  },
  {
    slug: 'rentabilidad-dividendo',
    titulo: 'Calculadora de Rentabilidad por Dividendo',
    tituloCorto: 'Rentabilidad Dividendo',
    categoria: 'Inversión y Ahorro',
    descripcion: 'Calcula el dividend yield sobre tu precio de compra o cotización actual y estima tu renta bruta y neta anual.',
    metaDescription: 'Calculadora de rentabilidad por dividendo (dividend yield). Estima tus ingresos anuales y mensuales brutos y netos por dividendos.'
  },
  {
    slug: 'rentabilidad-accion',
    titulo: 'Calculadora de Rentabilidad de una Acción de Bolsa',
    tituloCorto: 'Rentabilidad Acción',
    categoria: 'Inversión y Ahorro',
    descripcion: 'Calcula la ganancia o pérdida real de una operación en bolsa incluyendo comisiones, dividendos y TAE.',
    metaDescription: 'Calculadora de rentabilidad de acciones en bolsa. Incluye precio de compra y venta, comisiones, dividendos y plusvalía neta.'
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
    slug: 'inflacion-poder-adquisitivo',
    titulo: 'Calculadora de Inflación y Poder Adquisitivo',
    tituloCorto: 'Inflación',
    categoria: 'Inversión y Ahorro',
    descripcion: 'Comprueba cuánto valor pierde tu dinero con el paso de los años según la tasa de inflación anual.',
    metaDescription: 'Calculadora de inflación y poder adquisitivo. Calcula cuánto valdrán tus ahorros en el futuro descontando el IPC.'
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
    slug: 'gastos-mensuales-familia',
    titulo: 'Calculadora de Gastos Mensuales de una Familia',
    tituloCorto: 'Gastos Familiares',
    categoria: 'Inversión y Ahorro',
    descripcion: 'Organiza el presupuesto familiar por categorías, conoce el peso de cada gasto y calcula tu capacidad real de ahorro.',
    metaDescription: 'Calculadora de gastos mensuales de una familia. Controla vivienda, alimentación, suministros, transporte y ocio y calcula tu ahorro mensual.'
  },

  // Jubilación y Pensiones (3)
  {
    slug: 'plan-pensiones',
    titulo: 'Calculadora de Plan de Pensiones: Aportaciones y Ahorro Fiscal',
    tituloCorto: 'Plan de Pensiones',
    categoria: 'Jubilación y Pensiones',
    descripcion: 'Simula cuánto capital acumularás con tus aportaciones periódicas y el ahorro fiscal estimado en tu declaración.',
    metaDescription: 'Calculadora de plan de pensiones online. Calcula el capital futuro según rentabilidad y el ahorro fiscal estimado por tus aportaciones.'
  },
  {
    slug: 'rescate-plan-pensiones',
    titulo: 'Calculadora de Rescate y Comparación de Planes de Pensiones',
    tituloCorto: 'Rescate Plan Pensiones',
    categoria: 'Jubilación y Pensiones',
    descripcion: 'Compara el impacto fiscal y el dinero neto real al rescatar tu plan de pensiones en forma de capital, renta o mixto.',
    metaDescription: 'Calculadora de rescate de plan de pensiones. Compara cobrarlo en capital, en renta mensual o de forma mixta según tu tipo marginal.'
  },
  {
    slug: 'jubilacion-retiro',
    titulo: 'Calculadora de Jubilación o Retiro',
    tituloCorto: 'Jubilación y Retiro',
    categoria: 'Jubilación y Pensiones',
    descripcion: 'Calcula cuánto capital necesitas acumular para retirarte y qué ahorro mensual requiere tu objetivo.',
    metaDescription: 'Calculadora de jubilación y libertad financiera. Descubre cuánto dinero necesitas ahorrar al mes para complementar tu pensión.'
  },

  // Banca y Pagos (5)
  {
    slug: 'deposito-plazo-fijo',
    titulo: 'Calculadora de Depósito a Plazo Fijo',
    tituloCorto: 'Depósito Plazo Fijo',
    categoria: 'Banca y Pagos',
    descripcion: 'Simula los intereses brutos y netos de un depósito bancario según capital, TIN, TAE y plazo en meses o días.',
    metaDescription: 'Calculadora de depósitos a plazo fijo online. Descubre cuánto ganarás en intereses brutos y netos al vencimiento.'
  },
  {
    slug: 'cuenta-remunerada',
    titulo: 'Calculadora de Intereses de Cuenta Remunerada',
    tituloCorto: 'Cuenta Remunerada',
    categoria: 'Banca y Pagos',
    descripcion: 'Estima los intereses mensuales y anuales de una cuenta remunerada con aportaciones y saldo máximo remunerado.',
    metaDescription: 'Calculadora de intereses de cuentas remuneradas. Simula saldo, aportaciones, TIN, límite máximo remunerado y liquidación neta.'
  },
  {
    slug: 'comisiones-paypal',
    titulo: 'Calculadora de Comisiones de PayPal',
    tituloCorto: 'Comisiones PayPal',
    categoria: 'Banca y Pagos',
    descripcion: 'Calcula cuánto recibirás tras la comisión de PayPal o qué importe exacto debes enviar para que llegue una cantidad neta.',
    metaDescription: 'Calculadora de comisiones de PayPal online. Cálculo directo e inverso con tarifa porcentual y fija editable.'
  },
  {
    slug: 'calcular-iban',
    titulo: 'Calculadora y Validador de IBAN',
    tituloCorto: 'Calcular IBAN',
    categoria: 'Banca y Pagos',
    descripcion: 'Convierte tu número de cuenta español (CCC de 20 dígitos) a IBAN y valida códigos IBAN internacionales mediante MOD 97.',
    metaDescription: 'Calculadora y validador de IBAN gratis. Pasa de CCC español a código IBAN y verifica si un IBAN es válido.'
  },
  {
    slug: 'buscar-bic-swift',
    titulo: 'Buscador de Código BIC / SWIFT Bancario',
    tituloCorto: 'Código BIC / SWIFT',
    categoria: 'Banca y Pagos',
    descripcion: 'Consulta el código BIC o SWIFT de los principales bancos en España y Europa a partir del nombre de la entidad o código bancario.',
    metaDescription: 'Buscador de código BIC / SWIFT por banco o código de entidad. Encuentra el identificador para transferencias internacionales.'
  },

  // Inmobiliario y Deuda (3)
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

  // Sueldos, Laboral e IRPF (7)
  {
    slug: 'sueldo-neto',
    titulo: 'Calculadora de Sueldo Neto y Retenciones',
    tituloCorto: 'Sueldo Neto',
    categoria: 'Sueldos, Laboral e IRPF',
    descripcion: 'Convierte tu salario bruto anual en sueldo neto mensual en 12 o 14 pagas con cotizaciones a la Seguridad Social.',
    metaDescription: 'Calculadora de sueldo neto anual y mensual en España. Calcula retenciones de IRPF, Seguridad Social y paga extra.'
  },
  {
    slug: 'finiquito',
    titulo: 'Calculadora de Finiquito',
    tituloCorto: 'Finiquito',
    categoria: 'Sueldos, Laboral e IRPF',
    descripcion: 'Calcula el importe del finiquito por días trabajados del mes, vacaciones no disfrutadas y pagas extras prorrateadas.',
    metaDescription: 'Calculadora de finiquito laboral online. Calcula días del mes, vacaciones pendientes y parte proporcional de pagas extra.'
  },
  {
    slug: 'cuota-autonomos',
    titulo: 'Calculadora de Cuota de Autónomos (Seguridad Social)',
    tituloCorto: 'Cuota Autónomos',
    categoria: 'Sueldos, Laboral e IRPF',
    descripcion: 'Estima tu base de cotización y cuota mensual de autónomo en función de tus rendimientos netos con tramos editables.',
    metaDescription: 'Calculadora de cuota de autónomos de la Seguridad Social. Estima tu cuota mensual según ingresos netos y gastos deducibles.'
  },
  {
    slug: 'irpf-espana',
    titulo: 'Calculadora de IRPF en España (Régimen Común)',
    tituloCorto: 'IRPF España',
    categoria: 'Sueldos, Laboral e IRPF',
    descripcion: 'Calcula tu cuota íntegra, tipo marginal y tipo efectivo de IRPF aplicando los tramos estatales y autonómicos.',
    metaDescription: 'Calculadora de IRPF en España por tramos. Conoce tu tipo efectivo, retención real y salario neto tras impuestos.'
  },
  {
    slug: 'irpf-pais-vasco',
    titulo: 'Calculadora de IRPF en País Vasco',
    tituloCorto: 'IRPF País Vasco',
    categoria: 'Sueldos, Laboral e IRPF',
    descripcion: 'Simulador específico con la tarifa foral de Bizkaia, Gipuzkoa y Álava y sus deducciones propias.',
    metaDescription: 'Calculadora de IRPF en País Vasco (Bizkaia, Gipuzkoa y Álava). Calcula tu sueldo neto con los tramos forales vascos.'
  },
  {
    slug: 'irpf-navarra',
    titulo: 'Calculadora de IRPF en Navarra',
    tituloCorto: 'IRPF Navarra',
    categoria: 'Sueldos, Laboral e IRPF',
    descripcion: 'Calcula tu tributación y salario neto según la escala autonómica foral de la Hacienda Foral de Navarra.',
    metaDescription: 'Calculadora de IRPF en Navarra. Simula tu retención y salario neto aplicando los tramos de la Hacienda Foral de Navarra.'
  },
  {
    slug: 'comparativa-irpf',
    titulo: 'Comparativa IRPF: España vs País Vasco vs Navarra',
    tituloCorto: 'Comparativa IRPF',
    categoria: 'Sueldos, Laboral e IRPF',
    descripcion: 'Introduce un mismo salario bruto y compara al instante cuánto cobras neto en Régimen Común, País Vasco y Navarra.',
    metaDescription: 'Comparador simultáneo de IRPF y sueldo neto entre España (régimen común), País Vasco y Navarra con el mismo salario bruto.',
    badge: 'Comparador'
  }
];
