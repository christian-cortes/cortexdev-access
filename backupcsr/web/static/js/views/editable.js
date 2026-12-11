/* Edición inline por celda (estilo hoja de cálculo) para las tablas de gestión.
   Clic en el valor (o en el lápiz) → input/select → Enter/blur guarda, Esc cancela.
   `onSave` recibe el valor nuevo y devuelve una promesa; si falla, revierte. */
import { el, toast } from '../ui.js';

function defaultFormat(value) {
  return value === null || value === undefined || value === '' ? '—' : String(value);
}

export function editableField(opts) {
  const wrap = el('div', { class: 'detail-field' });
  wrap.appendChild(el('div', { class: 'muted small', text: opts.label }));
  const host = el('div', { class: 'ie-host' });
  wrap.appendChild(host);
  const fmt = opts.format || defaultFormat;
  let value = opts.value;

  function renderView() {
    host.innerHTML = '';
    if (opts.type === 'toggle') {
      const on = !!value;
      const btn = el('button', {
        type: 'button',
        class: 'btn btn-sm ' + (on ? 'btn-success' : 'btn-outline-secondary'),
        disabled: opts.editable ? null : 'disabled',
      }, [
        el('i', { class: 'fa-solid ' + (on ? 'fa-toggle-on' : 'fa-toggle-off') + ' me-1' }),
        el('span', { text: on ? 'Habilitada' : 'Deshabilitada' }),
      ]);
      if (opts.editable) btn.addEventListener('click', () => commit(!on));
      host.appendChild(btn);
      return;
    }
    const row = el('div', { class: 'd-flex align-items-center gap-1' });
    row.appendChild(el('span', {
      class: 'ie-text' + (opts.mono ? ' mono' : ''), text: fmt(value),
    }));
    if (opts.editable) {
      row.appendChild(el('button', {
        type: 'button', class: 'btn btn-sm btn-link p-0', title: 'Editar «' + opts.label + '»',
        'aria-label': 'Editar ' + opts.label, onclick: edit,
      }, [el('i', { class: 'fa-solid fa-pen-to-square' })]));
    }
    host.appendChild(row);
  }

  function edit() {
    host.innerHTML = '';
    let input;
    if (opts.type === 'select') {
      input = el('select', { class: 'form-select form-select-sm' });
      (opts.options || []).forEach((opt) => input.appendChild(el('option', {
        value: opt.value, text: opt.label, selected: String(opt.value) === String(value) ? 'selected' : null,
      })));
    } else if (opts.type === 'textarea') {
      input = el('textarea', { class: 'form-control form-control-sm', rows: '2' });
      input.value = value === null || value === undefined ? '' : String(value);
    } else {
      input = el('input', {
        class: 'form-control form-control-sm',
        type: opts.type === 'number' ? 'number' : 'text',
        placeholder: opts.placeholder || '',
      });
      input.value = value === null || value === undefined ? '' : String(value);
    }
    host.appendChild(el('div', { class: 'd-flex align-items-center gap-1' }, [input]));
    input.focus();
    if (input.select) { try { input.select(); } catch (e) { /* noop */ } }

    let done = false;
    const finish = (ok) => {
      if (done) return;
      done = true;
      if (!ok) { renderView(); return; }
      let next = input.value;
      if (opts.type === 'number') next = next === '' ? null : Number(next);
      else next = String(next).trim();
      if (next === value) { renderView(); return; }
      commit(next);
    };
    input.addEventListener('keydown', (event) => {
      if (event.key === 'Enter' && opts.type !== 'textarea') { event.preventDefault(); finish(true); }
      else if (event.key === 'Escape') { event.preventDefault(); finish(false); }
    });
    input.addEventListener('blur', () => finish(true));
  }

  async function commit(next) {
    if (!opts.onSave) { value = next; renderView(); return; }
    try {
      await opts.onSave(next);
      value = next;
      toast(opts.label + ' actualizado', 'ok');
      renderView();
    } catch (err) {
      toast('No se pudo guardar «' + opts.label + '»: ' + err.message, 'err');
      renderView();
    }
  }

  renderView();
  return wrap;
}
