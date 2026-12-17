export interface MarketFAQ {
  pregunta: string;
  respuesta: string;
}

export type MarketFilterKey =
  | "isIbex35"
  | "inContinuo"
  | "isEuroStoxx50"
  | "isCac40"
  | "isDax40"
  | "isFtseMib"
  | "isFtse100"
  | "isNasdaq100"
  | "isDowJones30";

export interface MarketConfig {
  slug: string;
  name: string;
  shortName: string;
  region: string;
  exchange: string;
  filterKey: MarketFilterKey;
  title: string;
  description: string;
  h1: string;
  subtitle: string;
  introTitulo: string;
  introParrafos: string[];
  faqs: MarketFAQ[];
}

export const MERCADOS_SEO: Record<string, MarketConfig> = {
  "ibex-35": {
    slug: "ibex-35",
    name: "IBEX 35",
    shortName: "IBEX 35",
    region: "Bolsa Española (BME)",
    exchange: "Bolsa de Madrid · EUR",
    filterKey: "isIbex35",
    title: "Acciones del IBEX 35 hoy: Cotizaciones, PER y Dividendos | MundoTrading",
    description:
      "Tabla completa del IBEX 35 actualizada con cotizaciones, variación diaria, rentabilidad a 12 meses, PER, P/Valor Contable y dividendos de las 35 empresas.",
    h1: "Cotizaciones del IBEX 35 hoy",
    subtitle:
      "Consulta y ordena las empresas del principal selectivo español por rentabilidad, PER, valor contable y dividendo, con acceso directo a la ficha y gráfico de cada valor.",
    introTitulo: "Cómo analizar las acciones del IBEX 35 con esta tabla",
    introParrafos: [
      "El IBEX 35 es el índice bursátil de referencia de la Bolsa Española (BME) y reúne a los valores más líquidos y representativos cotizados en el mercado continuo nacional.",
      "Esta tabla permite comparar rápidamente el comportamiento diario y anual de cada cotizada junto con sus múltiplos de valoración (PER y Precio/Valor Contable) y su rentabilidad por dividendo para detectar oportunidades de valor o rentas."
    ],
    faqs: [
      {
        pregunta: "¿Cuántas empresas componen el IBEX 35 y quién decide sus cambios?",
        respuesta:
          "El índice está formado habitualmente por 35 compañías seleccionadas según su volumen negociado y capitalización ajustada por capital flotante. El Comité Asesor Técnico de BME revisa periódicamente su composición."
      },
      {
        pregunta: "¿Qué diferencia hay entre el IBEX 35 y el Mercado Continuo?",
        respuesta:
          "El IBEX 35 incluye únicamente los valores más líquidos de la bolsa española, mientras que el Mercado Continuo (SIBE) engloba también empresas de mediana y pequeña capitalización."
      },
      {
        pregunta: "¿Cómo se interpretan el PER y el P/Patrimonio Neto en banca o energía?",
        respuesta:
          "El PER mide cuántos años de beneficios se pagan por la acción y el ratio P/Patrimonio Neto compara el precio bursátil con el valor contable por acción. En sectores intensivos en capital como la banca o las eléctricas conviene compararlos siempre frente a sus competidores del mismo sector."
      }
    ]
  },
  "mercado-continuo": {
    slug: "mercado-continuo",
    name: "Mercado Continuo Español",
    shortName: "Mercado Continuo",
    region: "Bolsa Española (BME)",
    exchange: "SIBE · España · EUR",
    filterKey: "inContinuo",
    title: "Mercado Continuo Español: Acciones, Cotizaciones, PER y Dividendos | MundoTrading",
    description:
      "Listado completo del Mercado Continuo español (SIBE) con cotizaciones, variación diaria, rentabilidad a 12 meses, PER, P/VC y dividendos de acciones del IBEX 35 y small caps.",
    h1: "Cotizaciones del Mercado Continuo Español",
    subtitle:
      "Explora las acciones cotizadas en el SIBE español —incluyendo los valores del IBEX 35 junto con medianas y pequeñas capitalizadas— ordenables por fundamentales y dividendo.",
    introTitulo: "Qué ofrece el Mercado Continuo más allá del IBEX 35",
    introParrafos: [
      "El Mercado Continuo o Sistema de Interconexión Bursátil Español (SIBE) conecta las cuatro bolsas españolas y agrupa tanto a las grandes compañías del IBEX 35 como a empresas industriales, inmobiliarias, tecnológicas y farmacéuticas de menor tamaño.",
      "Utiliza los filtros rápidos (Suben hoy, Con dividendo o P/VC < 1x) y las etiquetas IBEX 35 para localizar compañías menos seguidas por los grandes índices o con múltiplos de valoración exigentes a la baja."
    ],
    faqs: [
      {
        pregunta: "¿Están las empresas del IBEX 35 incluidas en el Mercado Continuo?",
        respuesta:
          "Sí. Todas las cotizadas del IBEX 35 negocian dentro del Mercado Continuo español; en esta tabla aparecen identificadas con la etiqueta IBEX 35 para distinguirlas fácilmente."
      },
      {
        pregunta: "¿Por qué algunas acciones pequeñas del Continuo muestran PER vacío?",
        respuesta:
          "Cuando una empresa registra pérdidas en los últimos doce meses o no dispone de beneficio por acción positivo reportado, el ratio PER no resulta interpretable y se muestra con un guion."
      },
      {
        pregunta: "¿Qué ventaja tiene filtrar por P/VC inferior a 1x?",
        respuesta:
          "Un ratio Precio/Valor Contable menor que 1x indica que la capitalización bursátil está por debajo del patrimonio neto contable de la empresa. Suele utilizarse como primer filtro en estrategias de inversión en valor, aunque siempre requiere revisar deuda y calidad de los activos."
      }
    ]
  },
  "euro-stoxx-50": {
    slug: "euro-stoxx-50",
    name: "Euro Stoxx 50",
    shortName: "Euro Stoxx 50",
    region: "Bolsa Europea",
    exchange: "Zona Euro · EUR",
    filterKey: "isEuroStoxx50",
    title: "Acciones del Euro Stoxx 50: Cotización, PER y Dividendos | MundoTrading",
    description:
      "Tabla actualizada con las acciones del Euro Stoxx 50 ordenables por rentabilidad a 12 meses, PER, P/Valor Contable y dividendo. Datos y gráficos de los gigantes de la Zona Euro.",
    h1: "Cotizaciones del Euro Stoxx 50",
    subtitle:
      "Las principales multinacionales líderes de la Zona Euro en una sola tabla comparativa con cotizaciones en euros, ratios de valoración y rentabilidad por dividendo.",
    introTitulo: "Un índice clave para invertir en grandes empresas europeas",
    introParrafos: [
      "El Euro Stoxx 50, diseñado por STOXX, reúne a las mayores compañías cotizadas de distintos países de la Zona Euro —como Francia, Alemania, España, Italia o Países Bajos— destacando por su diversificación sectorial en lujo, banca, tecnología industrial, energía y consumo.",
      "Ordena por rentabilidad a 12 meses para identificar qué sectores europeos lideran el momento de mercado o por dividendo para construir una cartera en euros sin riesgo de divisa."
    ],
    faqs: [
      {
        pregunta: "¿El Euro Stoxx 50 incluye empresas de Reino Unido o Suiza?",
        respuesta:
          "No. A diferencia del STOXX Europe 600, el Euro Stoxx 50 incluye exclusivamente compañías domiciliadas en países de la Zona Euro que cotizan en euros."
      },
      {
        pregunta: "¿Hay riesgo de divisa para un inversor español al comprar acciones del Euro Stoxx 50?",
        respuesta:
          "No existe riesgo de tipo de cambio directo en la cotización porque los valores se negocian en euros, aunque muchas de sus multinacionales facturan gran parte de sus ingresos fuera de Europa."
      },
      {
        pregunta: "¿Qué diferencia hay entre el Euro Stoxx 50 y el DAX o el CAC 40?",
        respuesta:
          "El DAX 40 y el CAC 40 son índices nacionales de Alemania y Francia respectivamente, mientras que el Euro Stoxx 50 selecciona a los líderes de toda la eurozona."
      }
    ]
  },
  "cac-40": {
    slug: "cac-40",
    name: "CAC 40",
    shortName: "CAC 40",
    region: "Bolsa Europea",
    exchange: "Euronext París · EUR",
    filterKey: "isCac40",
    title: "Acciones del CAC 40 (Francia): Cotizaciones, PER y Dividendos | MundoTrading",
    description:
      "Consulta las acciones del CAC 40 de la Bolsa de París con precios en euros, variación diaria, rentabilidad a 12 meses, PER y dividendos actualizados.",
    h1: "Cotizaciones del CAC 40 (Francia)",
    subtitle:
      "Sigue en detalle a las mayores compañías cotizadas en Euronext París, desde grandes grupos de lujo y consumo hasta banca, industria aeroespacial y energía.",
    introTitulo: "Qué define al selectivo francés CAC 40",
    introParrafos: [
      "El CAC 40 es el principal indicador bursátil de Francia y agrupa a 40 valores de referencia negociados en Euronext París ponderados por capitalización ajustada al free float.",
      "Es un mercado especialmente seguido por su elevada exposición global a bienes de lujo, cosmética, energía, automoción e infraestructuras, con compañías que habitualmente generan buena parte de sus ventas fuera de Francia."
    ],
    faqs: [
      {
        pregunta: "¿Qué tipo de empresas tienen mayor peso histórico en el CAC 40?",
        respuesta:
          "Históricamente el índice destaca por el peso del sector del lujo y consumo discrecional, la industria aeroespacial y farmacéutica, las utilities energéticas y la gran banca francesa."
      },
      {
        pregunta: "¿En qué divisa cotizan las acciones del CAC 40?",
        respuesta:
          "Todas las compañías del CAC 40 cotizan en euros (EUR) dentro de la plataforma Euronext París."
      },
      {
        pregunta: "¿Cómo comparar dos acciones del CAC 40 por valoración?",
        respuesta:
          "Puedes ordenar la tabla por PER o por P/Patrimonio Neto y pulsar en cada compañía para ver su ficha detallada con rentabilidad histórica por plazos, deuda y consenso de analistas."
      }
    ]
  },
  "dax-40": {
    slug: "dax-40",
    name: "DAX 40",
    shortName: "DAX 40",
    region: "Bolsa Europea",
    exchange: "Bolsa de Fráncfort (Xetra) · EUR",
    filterKey: "isDax40",
    title: "Acciones del DAX 40 (Alemania): Cotización, PER y Dividendos | MundoTrading",
    description:
      "Todas las acciones del DAX 40 alemán en una tabla ordenable con cotización, variación diaria, rentabilidad a 12 meses, PER, P/Valor Contable y dividendos.",
    h1: "Cotizaciones del DAX 40 (Alemania)",
    subtitle:
      "Analiza los valores principales de la Bolsa de Fráncfort (Xetra) ordenando por evolución anual, múltiplos de valoración y rentabilidad por dividendo.",
    introTitulo: "Particularidades del índice alemán DAX 40",
    introParrafos: [
      "El DAX 40 representa a las mayores y más líquidas corporaciones cotizadas en la Bolsa de Fráncfort (Deutsche Börse / Xetra) y refleja el pulso industrial, tecnológico, químico, asegurador y automovilístico de la economía alemana.",
      "Una característica diferencial del índice DAX es que su versión más habitual de referencia se calcula con dividendos reinvertidos (Performance Index o total return), a diferencia del IBEX 35 o el CAC 40 convencionales que no incluyen dividendos en el precio."
    ],
    faqs: [
      {
        pregunta: "¿Por qué se compara con cuidado la evolución del DAX 40 con el IBEX 35?",
        respuesta:
          "El DAX estándar incorpora el efecto de los dividendos reinvertidos en su cotización, mientras que el IBEX 35 convencional es un índice de precios sin dividendos. Para comparar ambos de forma homogénea debe usarse el IBEX 35 con Dividendos."
      },
      {
        pregunta: "¿Qué sectores predominan en la bolsa alemana?",
        respuesta:
          "Tienen gran protagonismo la industria manufacturera y aeroespacial, el software empresarial, la automoción, la química, los seguros y la salud."
      },
      {
        pregunta: "¿Cómo ver los valores más baratos del DAX 40 por PER?",
        respuesta:
          "Haz clic en el botón PER de la barra superior o en el encabezado de la columna para ordenar automáticamente las compañías alemanas de menor a mayor múltiplo."
      }
    ]
  },
  "ftse-mib": {
    slug: "ftse-mib",
    name: "FTSE MIB",
    shortName: "FTSE MIB",
    region: "Bolsa Europea",
    exchange: "Borsa Italiana (Milán) · EUR",
    filterKey: "isFtseMib",
    title: "Acciones del FTSE MIB (Italia): Cotizaciones, PER y Dividendos | MundoTrading",
    description:
      "Tabla completa del FTSE MIB de la Bolsa de Milán con cotizaciones en euros, variación diaria, rentabilidad a 12 meses, PER y rentabilidad por dividendo.",
    h1: "Cotizaciones del FTSE MIB (Italia)",
    subtitle:
      "Consulta las principales cotizadas de Borsa Italiana en Milán con métricas de valoración, comportamiento anual y dividendos actualizados.",
    introTitulo: "Claves para seguir el índice italiano FTSE MIB",
    introParrafos: [
      "El FTSE MIB es el índice de referencia de Borsa Italiana (Milán) y concentra a las mayores empresas del mercado italiano por capitalización ajustada al capital flotante y liquidez diaria.",
      "El selectivo italiano cuenta tradicionalmente con un peso notable en banca, aseguradoras, energía, infraestructuras y marcas industriales o de automoción de alcance internacional, lo que suele traducirse en rentabilidades por dividendo competitivas."
    ],
    faqs: [
      {
        pregunta: "¿Qué significa FTSE MIB?",
        respuesta:
          "Es el acrónimo de Milano Indice di Borsa gestionado por FTSE Russell en colaboración con Borsa Italiana, y agrupa a las compañías líderes de la Bolsa de Milán."
      },
      {
        pregunta: "¿En qué divisa se expresan los precios del FTSE MIB?",
        respuesta:
          "Todos los valores incluidos en el FTSE MIB cotizan en euros (EUR) dentro de la Bolsa de Milán."
      },
      {
        pregunta: "¿Dónde consultar el gráfico y ratios completos de una empresa italiana?",
        respuesta:
          "Pulsa en el nombre de cualquier empresa de la tabla para abrir su ficha individual con gráfico histórico, rentabilidades por plazos, deuda, ROE y consenso de analistas."
      }
    ]
  },
  "ftse-100": {
    slug: "ftse-100",
    name: "FTSE 100",
    shortName: "FTSE 100",
    region: "Bolsa Europea",
    exchange: "London Stock Exchange · GBP",
    filterKey: "isFtse100",
    title: "Acciones del FTSE 100 (Londres): Cotizaciones, PER y Dividendos | MundoTrading",
    description:
      "Tabla actualizada con las compañías del FTSE 100 de la Bolsa de Londres (LSE). Precios en libras (GBP), rentabilidad a 12 meses, PER y dividendos.",
    h1: "Cotizaciones del FTSE 100 (Reino Unido)",
    subtitle:
      "Analiza los principales valores de la Bolsa de Londres (LSE) con precios en su divisa local (GBP), variación diaria, múltiplos fundamentales y dividendos.",
    introTitulo: "Qué tener en cuenta al analizar acciones británicas del FTSE 100",
    introParrafos: [
      "El FTSE 100 reúne a las mayores sociedades cotizadas en la Bolsa de Londres (London Stock Exchange) y tiene un carácter marcadamente internacional: una elevada proporción de los ingresos de sus compañías procede de fuera del Reino Unido.",
      "Presenta una presencia destacada en banca, farmacia, bienes de consumo básico, energía y minería, y sus precios en esta tabla se muestran en libras esterlinas (GBP) para respetar la divisa real de cotización en Londres."
    ],
    faqs: [
      {
        pregunta: "¿En qué moneda aparecen los precios de las acciones del FTSE 100?",
        respuesta:
          "Las cotizaciones se muestran en libras esterlinas (GBP, £), que es la divisa de referencia del London Stock Exchange."
      },
      {
        pregunta: "¿Qué diferencia hay entre invertir en el FTSE 100 y en el Euro Stoxx 50?",
        respuesta:
          "Además de la exposición geográfica al Reino Unido y al peso sectorial en materias primas y consumo defensivo, las acciones del FTSE 100 conllevan exposición a la evolución de la libra esterlina frente al euro."
      },
      {
        pregunta: "¿Por qué suele buscarse el FTSE 100 para estrategias de dividendo?",
        respuesta:
          "Muchas multinacionales maduras de la Bolsa de Londres —especialmente en energía, banca, aseguradoras y consumo defensivo— mantienen políticas históricas de reparto de dividendos periódicos."
      }
    ]
  },
  "nasdaq-100": {
    slug: "nasdaq-100",
    name: "Nasdaq 100",
    shortName: "Nasdaq 100",
    region: "Bolsa Estadounidense (Wall Street)",
    exchange: "Nasdaq · EE. UU. · USD",
    filterKey: "isNasdaq100",
    title: "Acciones del Nasdaq 100 hoy: Cotizaciones, PER y Rentabilidad | MundoTrading",
    description:
      "Tabla completa del Nasdaq 100 con las mayores tecnológicas y de crecimiento de Wall Street. Precios en dólares (USD), rentabilidad a 12 meses, PER y dividendos.",
    h1: "Cotizaciones del Nasdaq 100",
    subtitle:
      "Sigue a las grandes compañías no financieras del mercado Nasdaq en Estados Unidos, ordenables por rentabilidad anual, PER, valor contable y dividendo.",
    introTitulo: "Cómo interpretar las valoraciones del Nasdaq 100",
    introParrafos: [
      "El Nasdaq 100 agrupa a 100 de las mayores compañías nacionales e internacionales no financieras cotizadas en el mercado Nasdaq estadounidense, convirtiéndose en el barómetro global del sector tecnológico, semiconductores, software, biotecnología y comercio digital.",
      "Dado el enfoque de crecimiento de muchas de sus integrantes, es habitual encontrar ratios PER y P/Patrimonio Neto más elevados y rentabilidades por dividendo más bajas que en índices europeos tradicionales."
    ],
    faqs: [
      {
        pregunta: "¿Incluye bancos el Nasdaq 100?",
        respuesta:
          "No. A diferencia del S&P 500 o el Dow Jones, las reglas del Nasdaq 100 excluyen expresamente a las entidades del sector financiero."
      },
      {
        pregunta: "¿En qué divisa cotizan las acciones de esta tabla?",
        respuesta:
          "Todas las cotizaciones del Nasdaq 100 se expresan en dólares estadounidenses (USD, $). Ten en cuenta la variación EUR/USD si inviertes desde la Zona Euro."
      },
      {
        pregunta: "¿Por qué muchas compañías del Nasdaq 100 tienen dividendo 0,00%?",
        respuesta:
          "Las empresas en fase de fuerte crecimiento suelen reinvertir sus beneficios en innovación, expansión o recompras de acciones en lugar de repartir dividendos en efectivo."
      }
    ]
  },
  "dow-jones": {
    slug: "dow-jones",
    name: "Dow Jones 30",
    shortName: "Dow Jones 30",
    region: "Bolsa Estadounidense (Wall Street)",
    exchange: "NYSE / Nasdaq · EE. UU. · USD",
    filterKey: "isDowJones30",
    title: "Acciones del Dow Jones 30: Cotizaciones, PER y Dividendos | MundoTrading",
    description:
      "Listado completo de las 30 corporaciones del Dow Jones Industrial Average. Precios en dólares (USD), rentabilidad a 12 meses, PER y dividendos actualizados.",
    h1: "Cotizaciones del Dow Jones 30",
    subtitle:
      "Consulta las 30 grandes corporaciones consolidadas de Estados Unidos que componen el Dow Jones Industrial Average con precios en USD y métricas fundamentales.",
    introTitulo: "Qué distingue al Dow Jones 30 de otros índices de Wall Street",
    introParrafos: [
      "El Dow Jones Industrial Average (DJIA) es uno de los índices bursátiles más antiguos e icónicos del mundo y sigue la evolución de 30 grandes corporaciones estadounidenses líderes en tecnología, salud, banca, consumo e industria.",
      "A diferencia del Nasdaq 100 o el S&P 500 —ponderados por capitalización—, el Dow Jones está ponderado por el precio individual de cada acción, de modo que las empresas con cotización nominal más alta ejercen mayor influencia en el movimiento del índice."
    ],
    faqs: [
      {
        pregunta: "¿Cómo se pondera el Dow Jones 30?",
        respuesta:
          "Es un índice ponderado por precio (price-weighted): cada valor influye en proporción al precio en dólares de una acción individual, no a su capitalización bursátil total."
      },
      {
        pregunta: "¿Qué divisa se muestra en la tabla del Dow Jones 30?",
        respuesta:
          "Los precios se muestran en dólares estadounidenses (USD, $), que es la moneda en la que negocian sus 30 componentes en NYSE y Nasdaq."
      },
      {
        pregunta: "¿Cuántas empresas componen el índice?",
        respuesta:
          "El Dow Jones Industrial Average reúne exactamente a 30 grandes compañías estadounidenses seleccionadas por el comité editorial de S&P Dow Jones Indices."
      }
    ]
  }
};

export const MERCADOS_ORDER = [
  "ibex-35",
  "mercado-continuo",
  "euro-stoxx-50",
  "cac-40",
  "dax-40",
  "ftse-mib",
  "ftse-100",
  "nasdaq-100",
  "dow-jones"
] as const;
