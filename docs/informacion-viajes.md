# Restricciones de los viajes: duración y lo que cobra el conductor

> Este documento complementa a [restricciones.md](restricciones.md), que recoge las restricciones laborales (tiempo, capacitación y calendario) del convenio de Granada. Aquí nos centramos en cuánto dura un viaje, qué normas lo limitan y cuánto cobra el conductor por hacerlo. El objetivo es tener un modelo de restricciones de los viajes que sirva para los dos problemas de la HU_01: viajes lejanos seguidos (#151) y diferencias de ingresos entre camioneros (#177).

## 1. Normas que limitan un viaje

A un conductor asalariado le afectan dos normas a la vez, y se aplican las dos simultáneamente; no se elige una u otra:

- El **Reglamento (CE) 561/2006**, modificado por el Reglamento (UE) 2020/1054 (Paquete de Movilidad), regula el **tiempo de conducción y de descanso**.
- El **convenio colectivo de Granada** (junto con el RD 1561/1995) regula la **jornada laboral**, que además de conducir incluye esperas, carga y descarga.

### Tiempos de conducción y descanso (normativa europea)

| Concepto | Valor |
|---|---|
| Conducción diaria | 9 h; hasta 10 h dos veces por semana |
| Conducción semanal | 56 h como máximo |
| Conducción en dos semanas consecutivas | 90 h como máximo |
| Pausa | 45 min tras 4 h 30 min de conducción como mucho (se puede dividir en 15 + 30 min) |
| Descanso diario | 11 h; se puede reducir a 9 h hasta tres veces entre dos descansos semanales |
| Descanso semanal | 45 h seguidas; cada dos semanas se puede reducir a 24 h, con compensación |
| Cuándo toca el descanso semanal | Como mucho después de seis periodos de 24 h de trabajo |
| Descanso semanal normal (45 h) | No se puede pasar en la cabina; la empresa tiene que pagar un alojamiento adecuado |
| Regreso del conductor | La empresa tiene que organizar el trabajo para que el conductor pueda volver a su domicilio o al centro de operaciones cada 4 semanas (cada 3 si ha encadenado dos descansos semanales reducidos) |

### Jornada y descansos (convenio de Granada)

| Concepto | Valor | Artículo |
|---|---|---|
| Trabajo efectivo de los conductores | 48 h semanales de media en cómputo semestral, sin pasar de 60 h en una semana | Arts. 25.1 y 25.2 |
| Tiempo de presencia (esperas, averías, comidas en ruta) | Hasta 20 h semanales más | Art. 25.4 |
| Descanso entre jornadas | 12 h; se puede reducir a 9 h si el servicio dura más de 12 h y ha habido un descanso de al menos 5 h seguidas durante la jornada | Art. 24.2 |
| Descansos semanales en el domicilio, transporte nacional | Al menos 7 de cada 12 | Art. 25.5 |
| Descansos semanales en el domicilio, transporte internacional | Al menos 5 de cada 12 | Art. 25.5 |
| Si no se cumplen | Un día laborable de permiso retribuido por cada descanso que falte | Art. 25.5 |

> Nota: [restricciones.md](restricciones.md) pone 7 de cada 12 también para el transporte internacional. Según el resumen del convenio consultado, en internacional son 5 de cada 12. Hay que comprobarlo en el texto del BOP y corregir uno de los dos documentos.

El descanso diario de 11 h (normativa europea, sobre la conducción) y el descanso entre jornadas de 12 h (convenio, sobre el trabajo) miden cosas distintas, así que hay que cumplir los dos. En la práctica, el de 12 h es el que más limita.

Fuentes:
- Comisión Europea: [Driving time and rest periods](https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en)
- Comisión Europea: [Mobility Package I – Driving and rest times](https://transport.ec.europa.eu/transport-modes/road/mobility-package-i/driving-rest-times_en)
- [Reglamento (UE) 2020/1054 (DOUE L 249, 31/07/2020)](https://boe.es/doue/2020/249/L00001-00016.pdf)
- [Convenio Colectivo de Transporte de Mercancías por Carretera de Granada 2024-2026](https://ccoo.app/convenio/convenio-colectivo-transporte-de-mercancias-por-carretera-de-granada/) (BOP de Granada n.º 128, de 4 de julio de 2024)
- [Resumen del convenio de Granada en TruckClock](https://truckclock.com/es/convenios/granada/)

## 2. Duración de los viajes

| Tipo de viaje | Ámbito | Duración orientativa |
|---|---|---|
| Corto | Misma provincia o localidades cercanas | Unas horas (dentro de una jornada) |
| Nacional | Entre provincias de España | De 1 a 3 días, según la distancia |
| Internacional | Fuera de España | Varios días; un viaje a Reino Unido ronda los 8-10 días ida y vuelta |

### Cómo se estima la duración

La duración de un viaje sale de la distancia y de los límites del apartado 1:

1. **Kilómetros por día.** Con 9 h de conducción y una velocidad media de unos 70 km/h (suposición nuestra para un camión, contando accesos y tráfico), salen unos 630 km al día.
2. **Días de conducción** = distancia / km por día, redondeando hacia arriba.
3. **Tiempo extra**: carga, descarga, esperas y pasos fronterizos o marítimos (por ejemplo, el Canal de la Mancha).
4. **Descanso semanal**: si el viaje dura más de seis días, el descanso semanal (45 h, o 24 h si toca reducido) cae fuera de casa y alarga el viaje. Además, si es un descanso normal, no se puede hacer en la cabina.

Ejemplo, Granada–Londres: unos 2.130 km por carretera. 2.130 / 630 ≈ 3,4, es decir, 4 días de conducción por sentido. Ida y vuelta son unos 8 días de conducción, más la carga y la descarga y el cruce del Canal. Por eso salen 8-10 días, y en un viaje así el descanso semanal cae fuera de casa. Dos viajes seguidos a Reino Unido ocupan casi todo un mes, que es lo que cuenta la HU_01 ("en 1 mes esté 2 días únicamente en casa"), y eso choca con la obligación de regresar cada 4 semanas y con los descansos en el domicilio del convenio.

Fuente de la distancia: [distanciaentre.org, Granada–Londres](https://www.distanciaentre.org/distancia-granada-londres/13209)

### Viaje lejano y viajes seguidos

Para detectar que a un camionero le tocan varios viajes lejanos seguidos (#151) hay que fijar qué es un viaje "lejano" y cuándo dos viajes son "seguidos". Los criterios son estos (#200):

- **Viaje lejano**: el que tiene `distancia_km` mayor de 700. Es el umbral con el que el convenio de Granada define el complemento de largo recorrido ("nacional habitual a más de 700 km de la base", art. 22.2, en la tabla de complementos del apartado 3).
- **Viajes seguidos**: dos viajes de un mismo camionero son seguidos si son contiguos cuando se ordenan sus viajes por fecha, es decir, si no tiene ningún otro viaje entre ellos. No importa cuántos días haya entre ambos.

Por qué se definen así:

- `Viaje` solo guarda `distancia_km`; no guarda si es nacional o internacional ni dónde está la base. Por eso el criterio usa solo la distancia, aunque el convenio también considera de largo recorrido el transporte internacional. Un viaje internacional de menos de 700 km (por ejemplo, a Portugal) no sería lejano. Si esto hace falta, habría que añadir el ámbito al modelo (apartado 5).
- No se mide "seguidos" con una ventana de días porque el modelo no guarda cuándo termina cada viaje, y la duración solo se estima (apartado 2). Tampoco hace falta para lo que cuenta la HU_01 ("de seguido"): que a un camionero le asignen un viaje lejano justo después de otro.

## 3. Cuánto cobra el conductor

### A quién se aplica el convenio

El convenio obliga a "todas las empresas y trabajadores incluidos en su ámbito funcional" (art. 4), es decir, a las empresas de transporte con sede en la provincia de Granada y a sus trabajadores asalariados. En las fuentes consultadas no se dice nada de las cooperativas ni de sus socios.

> Pregunta abierta: la HU_01 habla de una **cooperativa**. Si los camioneros son socios (por ejemplo, autónomos con camión propio) y no asalariados, no les afectan las tablas salariales ni las dietas del convenio, y lo normal es que cobren por viaje. Lo que significa "ganar más" en #177 depende de esto, así que conviene preguntarlo al autor de la HU_01.

### Salario base

Según las tablas del convenio (art. 11 y anexos I-III), el salario base de los conductores es **diario**. El salario anual es el diario por 455 días (365 más tres pagas extraordinarias de 30 días).

| Categoría | 2024 | 2025 | 2026 |
|---|---:|---:|---:|
| Conductor mecánico | 38,71 € | 39,87 € | 40,67 € |
| Conductor | 38,35 € | 39,50 € | 40,29 € |
| Conductor de mercancías peligrosas | 42,98 € | 44,27 € | 45,16 € |

Las cifras de 2026 solo aparecen en el resumen de TruckClock; habría que contrastarlas con el anexo III del [texto publicado en el BOP](https://bop.dipgra.es/export/sites/bop/.galleries/Documentos-Anuncios-en-PDF/firmado-1720047616558-final-462acf09-2.pdf).

### Complementos (2026)

| Complemento | Importe | Condición | Artículo |
|---|---:|---|---|
| Vehículos de más de 7.500 kg | 249,25 €/mes | Conducir vehículos de más de 7.500 kg de MMA | Art. 22.1 |
| Largo recorrido | 117,90 €/mes | Transporte internacional, o nacional habitual a más de 700 km de la base | Art. 22.2 |
| Nocturnidad | 20 % del salario base | Por cada hora o fracción trabajada entre las 22 h y las 6 h | Art. 16 |
| Antigüedad | 5 %, 10 %, 20 % y 25 % del salario base | A los 2, 4, 9 y 14 años | Art. 15 |
| Horas extraordinarias | Recargo mínimo del 60 % | Solo para quien no cobra los complementos del art. 22 | Art. 18 |

Los complementos del art. 22 no se aplican a los operadores de transporte, a las agencias de carga fraccionada ni a los titulares de tarjeta MDL (art. 22.3).

### Dietas (art. 21)

| Tipo de desplazamiento | Dieta completa | Reparto |
|---|---:|---|
| Nacional | 43,25 € | Comida 35 %, cena 25 %, pernoctación 30 %, desayuno 10 % |
| Internacional | 60,00 € | Comida 45 %, cena 35 %, desayuno 20 %; el alojamiento lo busca y lo paga la empresa |

Los importes son los mismos para 2024, 2025 y 2026. Cuándo se cobra cada parte:

- **Dieta completa**: cuando el servicio obliga a comer, cenar y dormir fuera de la residencia habitual.
- **Comida**: si se sale antes de las 12 h y se vuelve después de las 14 h.
- **Cena**: si se sale antes de las 20 h y se vuelve después de las 22 h.
- **Pernoctación**: si hay que dormir y desayunar fuera, o si se llega después de las 0 h.

### Qué cambia de un viaje a otro

El salario base y los complementos mensuales no dependen de qué viaje haga el conductor. Lo que sí cambia con cada viaje es:

- **Dietas**: dependen de los días fuera de casa y de si el viaje es nacional o internacional.
- **Nocturnidad**: depende de las horas trabajadas de noche.
- **Horas extraordinarias y tiempo de presencia**: dependen de las esperas y de la duración de la jornada.

De forma aproximada, lo que el conductor gana con un viaje es:

```
ingreso_viaje ≈ días_fuera × dieta(ámbito) + horas_nocturnas × plus_nocturnidad + horas_extra × precio_hora_extra
```

Por ejemplo, un viaje de 9 días a Reino Unido supone unos 9 × 60 = 540 € en dietas, y uno nacional de 2 días, 2 × 43,25 = 86,50 €. **Los viajes que más dinero le dejan al conductor son los largos, que son también los que más tiempo le tienen fuera de casa.** Los dos problemas de la HU_01 están relacionados: repartir el dinero de forma justa (#177) y repartir los viajes largos (#151) tiran en sentidos opuestos, y hay que tratarlos juntos.

## 4. Coste de los viajes para la empresa

Lo que cobra el camionero no es lo mismo que lo que le cuesta el viaje a la empresa. El Ministerio de Transportes publica un Observatorio de Costes del Transporte de Mercancías por Carretera, que incluye combustible, personal de conducción, mantenimiento, seguros, neumáticos, amortización, peajes y otros gastos, por tipo de vehículo (incluidas cisternas). Sirve para estimar el coste de un transporte, no lo que cobra el conductor por viaje.

Fuente:
- [Observatorio de Costes del Transporte de Mercancías por Carretera – Ministerio de Transportes](https://publicaciones.transportes.gob.es/observatorio-de-costes-del-transporte-de-mercancias-por-carretera-abril-2026)

## 5. Modelo de restricciones de un viaje

Con lo anterior, al asignar un viaje a un camionero hay que tener en cuenta tres cosas.

### Datos que se calculan a partir del viaje

- **Ámbito**: nacional o internacional.
- **Duración estimada** (en días): a partir de la distancia (`distancia_km`), con el cálculo del apartado 2.
- **Ingreso del conductor por el viaje**: a partir de la duración y del ámbito, con las dietas del apartado 3.

El modelo tiene un campo `Viaje.rentabilidad_euros`, pero no dice si es lo que el viaje le deja a la empresa (apartado 4) o lo que gana el conductor (apartado 3). Para #177 lo que importa es lo segundo. Hay que decidir qué significa y, si hace falta, separarlo en dos datos.

### Restricciones obligatorias (si no se cumplen, no se puede asignar el viaje)

- **Capacitación**: permiso C+E, mercancías peligrosas, y un conductor internacional novel no puede ir solo (ver [restricciones.md](restricciones.md)).
- **Disponibilidad** (`Disponibilidad`).
- **Horas de conducción que le quedan**: el viaje tiene que caber en lo que le falta para las 56 h semanales y las 90 h en dos semanas.
- **Vuelta a casa**: el viaje tiene que terminar a tiempo de cumplir el regreso cada 4 semanas (3 tras dos descansos reducidos seguidos) y los descansos semanales en el domicilio del convenio (7 de 12 en nacional, 5 de 12 en internacional).
- **Distancia máxima** que acepta el camionero (`Preferencias.distancia_max_km`, #182).
- **Mercancía especial**: solo se le asigna a quien la acepta (`Preferencias.acepta_mercancia_especial`, #192).

### Criterios de reparto (lo que se intenta equilibrar entre camioneros)

- **Ingresos acumulados** de cada camionero en un periodo (#177), a partir del historial de viajes que guarda la Oficina (`Oficina.viajes_por_camionero`).
- **Tiempo en casa acumulado** de cada camionero (#151).

Para tener en cuenta todo esto habría que guardar, además de lo que ya está en el modelo: el ámbito y la duración estimada de cada viaje, las horas de conducción de cada camionero en la semana y en las dos últimas semanas, sus descansos semanales (dónde y de qué tipo) y la fecha de su último regreso a casa.
