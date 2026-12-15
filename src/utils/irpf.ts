export interface DatosEntradaIRPF {
  brutoAnual: number;
  pagas: 12 | 14;
  edad: 'menor65' | '65a74' | '75omas';
  hijos: number;
  contrato: 'indefinido' | 'temporal';
  ccaaComun?: 'media' | 'madrid' | 'cataluna' | 'andalucia' | 'valencia' | 'galicia';
  territorioVasco?: 'bizkaia' | 'gipuzkoa' | 'alava';
}

export interface ResultadoIRPF {
  regimen: string;
  brutoAnual: number;
  seguridadSocial: number;
  baseImponible: number;
  cuotaIRPF: number;
  tipoEfectivo: number;
  tipoMarginal: number;
  netoAnual: number;
  netoMensual: number;
  pagaExtra: number;
  desgloseTramos: { tramo: string; tipo: number; cuota: number }[];
}

// Cotización Seguridad Social trabajador (2026)
export function calcularSeguridadSocial(brutoAnual: number, contrato: 'indefinido' | 'temporal'): number {
  const baseMinima = 15876;
  const baseMaxima = 61214;
  const baseCotizacion = Math.min(Math.max(brutoAnual, baseMinima), baseMaxima);
  if (brutoAnual <= 0) return 0;
  // 4.70% Contingencias comunes + 1.55% (o 1.60%) Desempleo + 0.10% FP + 0.15% MEI
  const tipoSS = contrato === 'indefinido' ? 0.065 : 0.0655;
  return Math.min(brutoAnual, baseCotizacion) * tipoSS;
}

function aplicarEscala(
  base: number,
  tramos: { hasta: number; tipo: number }[]
): { cuota: number; marginal: number; desglose: { tramo: string; tipo: number; cuota: number }[] } {
  if (base <= 0) {
    return { cuota: 0, marginal: tramos[0].tipo * 100, desglose: [] };
  }

  let cuotaTotal = 0;
  let limiteAnterior = 0;
  let marginal = tramos[0].tipo * 100;
  const desglose: { tramo: string; tipo: number; cuota: number }[] = [];

  for (const t of tramos) {
    if (base > limiteAnterior) {
      const baseTramo = Math.min(base, t.hasta) - limiteAnterior;
      const cuotaTramo = baseTramo * t.tipo;
      cuotaTotal += cuotaTramo;
      marginal = t.tipo * 100;
      const etiquetaHasta = t.hasta === Infinity ? 'en adelante' : `${t.hasta.toLocaleString('es-ES')} €`;
      desglose.push({
        tramo: `${limiteAnterior.toLocaleString('es-ES')} € – ${etiquetaHasta}`,
        tipo: +(t.tipo * 100).toFixed(2),
        cuota: cuotaTramo
      });
      limiteAnterior = t.hasta;
    } else {
      break;
    }
  }

  return { cuota: cuotaTotal, marginal, desglose };
}

// 1. RÉGIMEN COMÚN (ESPAÑA)
export function calcularIRPFEspana(datos: DatosEntradaIRPF): ResultadoIRPF {
  const ss = calcularSeguridadSocial(datos.brutoAnual, datos.contrato);
  const rendimientoNetoPrevio = Math.max(0, datos.brutoAnual - ss);

  // Gastos deducibles generales (2.000 €) + reducción art. 20 LIRPF rendimientos bajos
  const gastosGenerales = Math.min(rendimientoNetoPrevio, 2000);
  const rnt = Math.max(0, rendimientoNetoPrevio - gastosGenerales);

  let reduccionTrabajo = 0;
  if (rnt <= 14852) {
    reduccionTrabajo = 7302;
  } else if (rnt < 19747.5) {
    reduccionTrabajo = Math.max(0, 7302 - 1.4929 * (rnt - 14852));
  }

  const baseLiquidable = Math.max(0, rnt - reduccionTrabajo);

  // Mínimo personal y familiar
  let minimoPersonal = 5550;
  if (datos.edad === '65a74') minimoPersonal += 1150;
  if (datos.edad === '75omas') minimoPersonal += 2550;

  const minimosHijos = [2400, 2700, 4000, 4500];
  let minimoDescendientes = 0;
  for (let i = 0; i < datos.hijos; i++) {
    minimoDescendientes += minimosHijos[Math.min(i, 3)];
  }
  const minimoTotal = minimoPersonal + minimoDescendientes;

  // Ajuste ligero por CCAA (tarifa agregada estatal + autonómica)
  const ajusteCCAA: Record<string, number> = {
    media: 0,
    madrid: -0.008,
    andalucia: -0.004,
    galicia: -0.003,
    valencia: 0.006,
    cataluna: 0.009
  };
  const delta = ajusteCCAA[datos.ccaaComun || 'media'] ?? 0;

  const tramos = [
    { hasta: 12450, tipo: Math.max(0.175, 0.19 + delta) },
    { hasta: 20200, tipo: 0.24 + delta },
    { hasta: 35200, tipo: 0.30 + delta },
    { hasta: 60000, tipo: 0.37 + delta },
    { hasta: 300000, tipo: 0.45 + delta },
    { hasta: Infinity, tipo: 0.47 + delta }
  ];

  const resBase = aplicarEscala(baseLiquidable, tramos);
  const resMinimo = aplicarEscala(minimoTotal, tramos);

  const cuotaIRPF = Math.max(0, resBase.cuota - resMinimo.cuota);
  const netoAnual = Math.max(0, datos.brutoAnual - ss - cuotaIRPF);
  const tipoEfectivo = datos.brutoAnual > 0 ? (cuotaIRPF / datos.brutoAnual) * 100 : 0;

  const netoMensual = datos.pagas === 12 ? netoAnual / 12 : netoAnual / 14;
  const pagaExtra = datos.pagas === 14 ? netoAnual / 14 : 0;

  return {
    regimen: 'España (Régimen Común)',
    brutoAnual: datos.brutoAnual,
    seguridadSocial: ss,
    baseImponible: baseLiquidable,
    cuotaIRPF,
    tipoEfectivo,
    tipoMarginal: cuotaIRPF > 0 ? resBase.marginal : 0,
    netoAnual,
    netoMensual,
    pagaExtra,
    desgloseTramos: resBase.desglose
  };
}

// 2. PAÍS VASCO (BIZKAIA / GIPUZKOA / ÁLAVA)
export function calcularIRPFPaisVasco(datos: DatosEntradaIRPF): ResultadoIRPF {
  const ss = calcularSeguridadSocial(datos.brutoAnual, datos.contrato);
  const rnp = Math.max(0, datos.brutoAnual - ss);

  // Bonificación rendimiento del trabajo en normativa foral vasca
  let bonificacionTrabajo = 0;
  if (rnp <= 7500) {
    bonificacionTrabajo = Math.min(rnp, 4650);
  } else if (rnp <= 15000) {
    bonificacionTrabajo = 4650 - 0.25 * (rnp - 7500);
  } else {
    bonificacionTrabajo = 2775;
  }

  const baseLiquidable = Math.max(0, rnp - bonificacionTrabajo);

  // Escala general foral (Bizkaia / Gipuzkoa / Álava)
  const tramosVasco = [
    { hasta: 16030, tipo: 0.23 },
    { hasta: 32060, tipo: 0.28 },
    { hasta: 48090, tipo: 0.35 },
    { hasta: 68690, tipo: 0.40 },
    { hasta: 95110, tipo: 0.45 },
    { hasta: 126820, tipo: 0.46 },
    { hasta: 184950, tipo: 0.47 },
    { hasta: Infinity, tipo: 0.49 }
  ];

  const resBase = aplicarEscala(baseLiquidable, tramosVasco);

  // Minoración de cuota general + edad + descendientes (sistema foral vasco)
  let minoracionCuota = 1464;
  if (datos.edad === '65a74') minoracionCuota += 352;
  if (datos.edad === '75omas') minoracionCuota += 644;

  const deduccionesHijos = [616, 763, 1287, 1521];
  for (let i = 0; i < datos.hijos; i++) {
    minoracionCuota += deduccionesHijos[Math.min(i, 3)];
  }

  const cuotaIRPF = Math.max(0, resBase.cuota - minoracionCuota);
  const netoAnual = Math.max(0, datos.brutoAnual - ss - cuotaIRPF);
  const tipoEfectivo = datos.brutoAnual > 0 ? (cuotaIRPF / datos.brutoAnual) * 100 : 0;

  return {
    regimen: 'País Vasco (Régimen Foral)',
    brutoAnual: datos.brutoAnual,
    seguridadSocial: ss,
    baseImponible: baseLiquidable,
    cuotaIRPF,
    tipoEfectivo,
    tipoMarginal: cuotaIRPF > 0 ? resBase.marginal : 0,
    netoAnual,
    netoMensual: netoAnual / datos.pagas,
    pagaExtra: datos.pagas === 14 ? netoAnual / 14 : 0,
    desgloseTramos: resBase.desglose
  };
}

// 3. NAVARRA (HACIENDA FORAL DE NAVARRA)
export function calcularIRPFNavarra(datos: DatosEntradaIRPF): ResultadoIRPF {
  const ss = calcularSeguridadSocial(datos.brutoAnual, datos.contrato);
  const rnp = Math.max(0, datos.brutoAnual - ss);

  // Deducción por rendimientos del trabajo en Navarra
  let deduccionTrabajo = 0;
  if (rnp <= 10500) {
    deduccionTrabajo = Math.min(rnp, 3100);
  } else if (rnp < 18000) {
    deduccionTrabajo = 3100 - ((rnp - 10500) / 7500) * 1700;
  } else {
    deduccionTrabajo = 1400;
  }

  const baseLiquidable = Math.max(0, rnp - deduccionTrabajo);

  // Escala general IRPF Navarra
  const tramosNavarra = [
    { hasta: 4240, tipo: 0.13 },
    { hasta: 9540, tipo: 0.22 },
    { hasta: 20140, tipo: 0.25 },
    { hasta: 33920, tipo: 0.28 },
    { hasta: 48760, tipo: 0.355 },
    { hasta: 63600, tipo: 0.415 },
    { hasta: 84800, tipo: 0.44 },
    { hasta: 132500, tipo: 0.47 },
    { hasta: 185500, tipo: 0.49 },
    { hasta: 318000, tipo: 0.505 },
    { hasta: Infinity, tipo: 0.52 }
  ];

  const resBase = aplicarEscala(baseLiquidable, tramosNavarra);

  // Deducción en cuota por mínimo personal y familiar en Navarra
  let deduccionCuota = 905;
  if (datos.edad === '65a74') deduccionCuota += 235;
  if (datos.edad === '75omas') deduccionCuota += 540;

  const deduccionesHijosNavarra = [465, 535, 815, 1025];
  for (let i = 0; i < datos.hijos; i++) {
    deduccionCuota += deduccionesHijosNavarra[Math.min(i, 3)];
  }

  const cuotaIRPF = Math.max(0, resBase.cuota - deduccionCuota);
  const netoAnual = Math.max(0, datos.brutoAnual - ss - cuotaIRPF);
  const tipoEfectivo = datos.brutoAnual > 0 ? (cuotaIRPF / datos.brutoAnual) * 100 : 0;

  return {
    regimen: 'Navarra (Régimen Foral)',
    brutoAnual: datos.brutoAnual,
    seguridadSocial: ss,
    baseImponible: baseLiquidable,
    cuotaIRPF,
    tipoEfectivo,
    tipoMarginal: cuotaIRPF > 0 ? resBase.marginal : 0,
    netoAnual,
    netoMensual: netoAnual / datos.pagas,
    pagaExtra: datos.pagas === 14 ? netoAnual / 14 : 0,
    desgloseTramos: resBase.desglose
  };
}

export function formatoEUR(valor: number): string {
  return valor.toLocaleString('es-ES', { style: 'currency', currency: 'EUR', maximumFractionDigits: 2 });
}
