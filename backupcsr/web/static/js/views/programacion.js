/* Vista Programación: centro de gestión de tareas (tabla editable con acciones)
   + estado del cron. Reutiliza la tabla de jobs (panel.js) y el editor de
   ficha/horario (schedule.js). */
import { panel } from './panel.js?v=20';
import { schedule } from './schedule.js?v=2';

export const programacion = {
  id: 'programacion',
  admin: false,
  mount(ctx) {
    panel.mountTable(ctx);
    schedule.mount(ctx);
  },
  render(ctx) {
    panel.renderJobs(ctx.state);
    schedule.render(ctx);
  },
};
