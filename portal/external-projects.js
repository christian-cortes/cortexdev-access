(function () {
  'use strict';

  var container = document.getElementById('external-projects');
  var error = document.getElementById('external-error');
  var refreshMs = 30000;
  var timer;

  function element(tag, text, className) {
    var node = document.createElement(tag);
    if (text != null) node.textContent = text;
    if (className) node.className = className;
    return node;
  }

  function fmtPct(value) {
    return value == null ? '—' : value.toFixed(1) + '%';
  }

  var COPY_ICON = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>';
  var SHARE_ICON = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><line x1="8.6" y1="10.7" x2="15.4" y2="6.3"/><line x1="8.6" y1="13.3" x2="15.4" y2="17.7"/></svg>';
  var CHECK_ICON = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>';
  var ERROR_ICON = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>';

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      try {
        var area = document.createElement('textarea');
        area.value = text;
        area.setAttribute('readonly', '');
        area.style.position = 'fixed';
        area.style.opacity = '0';
        document.body.appendChild(area);
        area.select();
        var ok = document.execCommand('copy');
        document.body.removeChild(area);
        if (ok) resolve(); else reject(new Error('copy failed'));
      } catch (err) { reject(err); }
    });
  }

  function flashButton(button, html, title) {
    var original = button.innerHTML;
    var originalTitle = button.title;
    button.innerHTML = html;
    button.title = title;
    button.disabled = true;
    window.setTimeout(function () {
      button.innerHTML = original;
      button.title = originalTitle;
      button.disabled = false;
    }, 1200);
  }

  function actionButton(kind, url, name) {
    var button = element('button', null, 'btn btn-sm btn-link text-body-secondary p-0 action-btn');
    button.type = 'button';
    button.innerHTML = kind === 'copy' ? COPY_ICON : SHARE_ICON;
    button.title = kind === 'copy' ? 'Copiar enlace' : 'Compartir';
    button.setAttribute('aria-label', button.title);
    button.addEventListener('click', function (event) {
      event.preventDefault();
      event.stopPropagation();
      if (kind === 'copy') {
        copyText(url).then(function () {
          flashButton(button, CHECK_ICON, 'Copiado');
        }).catch(function () {
          flashButton(button, '✕', 'No se pudo copiar');
        });
      } else if (navigator.share) {
        navigator.share({ title: name, url: url }).catch(function () {});
      } else {
        copyText(url).then(function () {
          flashButton(button, CHECK_ICON, 'Enlace copiado');
        }).catch(function () {});
      }
    });
    return button;
  }

  function projectIcon(project) {
    var iconUrl = project.icon && /^[a-zA-Z0-9_-]+\.(png|svg)$/i.test(project.icon)
      ? '/favicons/' + project.icon
      : project.icon_url;
    if (!iconUrl || !/^\/api\/external-projects\/\d+\/icon$|^\/favicons\/[a-zA-Z0-9_-]+\.(png|svg)$/i.test(iconUrl)) {
      return null;
    }
    var icon = element('img', null, 'app-icon');
    icon.src = iconUrl;
    icon.alt = '';
    icon.width = 18;
    icon.height = 18;
    icon.loading = 'lazy';
    icon.onerror = function () { this.remove(); };
    return icon;
  }

  function clampPct(value) {
    var number = Number(value);
    if (!isFinite(number)) return 0;
    return Math.max(0, Math.min(100, number));
  }

  function availabilityVariant(value) {
    if (value == null) return 'bg-secondary';
    if (value >= 99) return 'bg-success';
    if (value >= 90) return 'bg-warning';
    return 'bg-danger';
  }

  function metricBar(text, pct, variant) {
    var row = element('div', null, 'd-flex align-items-center gap-2');
    var value = element('span', text, 'metric-value small');
    value.style.minWidth = '3.6em';
    row.appendChild(value);
    if (pct != null) {
      var fill = element('div', null, 'progress-bar ' + variant);
      fill.style.width = clampPct(pct) + '%';
      var track = element('div', null, 'progress flex-grow-1');
      track.style.minWidth = '60px';
      track.setAttribute('role', 'progressbar');
      track.setAttribute('aria-valuemin', '0');
      track.setAttribute('aria-valuemax', '100');
      track.setAttribute('aria-valuenow', String(Math.round(clampPct(pct))));
      track.appendChild(fill);
      row.appendChild(track);
    }
    return row;
  }

  function availabilityLine(label, value) {
    var row = element('div', null, 'd-flex align-items-center gap-2');
    var tag = element('span', label, 'metric-value small');
    tag.style.minWidth = '2.2em';
    row.appendChild(tag);
    var track = element('div', null, 'progress flex-grow-1');
    track.style.minWidth = '60px';
    track.setAttribute('role', 'progressbar');
    track.setAttribute('aria-valuemin', '0');
    track.setAttribute('aria-valuemax', '100');
    track.setAttribute('aria-valuenow', String(Math.round(value == null ? 0 : clampPct(value))));
    var fill = element('div', null, 'progress-bar ' + availabilityVariant(value));
    fill.style.width = (value == null ? 0 : clampPct(value)) + '%';
    track.appendChild(fill);
    row.appendChild(track);
    var pct = element('span', fmtPct(value), 'metric-value small');
    pct.style.minWidth = '3.6em';
    pct.style.textAlign = 'right';
    row.appendChild(pct);
    return row;
  }

  function statePill(project) {
    var classes = { online: 'ok', auth: 'login', offline: 'err', unknown: 'unknown' };
    var labels = { online: 'Disponible', auth: 'Autenticación', offline: 'Caído', unknown: 'Pendiente' };
    var pill = element('span', labels[project.state] || 'Pendiente',
      'badge rounded-pill pill-' + (classes[project.state] || 'unknown'));
    if (project.error) pill.title = project.error;
    return pill;
  }

  function ensureErrorModal() {
    var modal = document.getElementById('external-error-modal');
    if (modal) return modal;
    modal = element('div', null, 'modal fade');
    modal.id = 'external-error-modal';
    modal.tabIndex = -1;
    modal.setAttribute('aria-hidden', 'true');
    modal.innerHTML =
      '<div class="modal-dialog modal-dialog-centered">' +
      '<div class="modal-content">' +
      '<div class="modal-header"><h5 class="modal-title" id="external-error-title">Errores</h5>' +
      '<button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Cerrar"></button></div>' +
      '<div class="modal-body" id="external-error-body"></div>' +
      '</div></div>';
    document.body.appendChild(modal);
    return modal;
  }

  function openErrorModal(project) {
    var modal = ensureErrorModal();
    modal.querySelector('#external-error-title').textContent = 'Errores · ' + project.name;
    var body = modal.querySelector('#external-error-body');
    body.textContent = '';
    var rows = [];
    if (project.error) rows.push(['Último error', project.error, 'font-monospace']);
    rows.push(['Fallos en 24h', String(project.errors_24h || 0)]);
    rows.push(['Estado', project.state]);
    if (project.code != null) rows.push(['Código HTTP', String(project.code)]);
    if (project.checked_at) rows.push(['Último chequeo', new Date(project.checked_at).toLocaleString()]);
    rows.forEach(function (item) {
      var block = element('div', null, 'mb-2');
      block.appendChild(element('div', item[0], 'small text-body-secondary'));
      block.appendChild(element('div', item[1], item[2] || ''));
      body.appendChild(block);
    });
    if (window.bootstrap && window.bootstrap.Modal) {
      window.bootstrap.Modal.getOrCreateInstance(modal).show();
    } else {
      window.alert(body.textContent);
    }
  }

  function unifiedRow(project, maxLatency) {
    var row = element('tr');

    var nameCell = element('td', null, 'name');
    nameCell.setAttribute('data-th', 'Proyecto');
    var icon = projectIcon(project);
    if (icon) nameCell.appendChild(icon);
    var safeUrl = null;
    try {
      var parsed = new URL(project.url);
      if (parsed.protocol === 'http:' || parsed.protocol === 'https:') safeUrl = parsed.href;
    } catch (e) { safeUrl = null; }
    if (safeUrl) {
      var link = element('a', project.name);
      link.href = safeUrl;
      link.target = '_blank';
      link.rel = 'noopener noreferrer';
      nameCell.appendChild(link);
    } else {
      nameCell.appendChild(document.createTextNode(project.name + ' (URL inválida)'));
    }
    var subtitle = element('div', null, 'd-flex align-items-center gap-2');
    subtitle.style.whiteSpace = 'normal';
    subtitle.appendChild(element('span', project.company, 'fw-bold fs-6'));
    if (safeUrl) {
      var actions = element('span', null, 'd-inline-flex align-items-center gap-1');
      actions.appendChild(actionButton('copy', safeUrl, project.name));
      actions.appendChild(actionButton('share', safeUrl, project.name));
      subtitle.appendChild(actions);
    }
    nameCell.appendChild(subtitle);
    row.appendChild(nameCell);

    var stateCell = element('td', null, 'status');
    stateCell.setAttribute('data-th', 'Estado');
    stateCell.appendChild(statePill(project));
    if (project.code != null) stateCell.appendChild(element('span', ' HTTP ' + project.code, 'meta'));
    row.appendChild(stateCell);

    var availCell = element('td');
    availCell.setAttribute('data-th', 'Disponibilidad');
    availCell.appendChild(availabilityLine('24h', project.availability_24h_pct));
    availCell.appendChild(availabilityLine('7d', project.availability_7d_pct));
    row.appendChild(availCell);

    var latencyCell = element('td');
    latencyCell.setAttribute('data-th', 'Latencia');
    var latencyPct = (project.latency_ms != null && maxLatency) ? (project.latency_ms / maxLatency * 100) : null;
    latencyCell.appendChild(metricBar(project.latency_ms != null ? project.latency_ms + ' ms' : '—', latencyPct, 'bg-info'));
    if (project.avg_latency_24h_ms != null) {
      latencyCell.appendChild(element('div', 'media 24h: ' + project.avg_latency_24h_ms + ' ms', 'meta'));
    }
    row.appendChild(latencyCell);

    var errorsCell = element('td', null, 'errors');
    errorsCell.setAttribute('data-th', 'Errores');
    errorsCell.style.textAlign = 'center';
    if (project.error || project.errors_24h) {
      var errorBtn = element('button', null, 'btn btn-sm btn-link p-0 ' + (project.error ? 'text-danger' : 'text-warning'));
      errorBtn.type = 'button';
      errorBtn.innerHTML = ERROR_ICON;
      errorBtn.title = 'Ver errores';
      errorBtn.setAttribute('aria-label', 'Ver errores');
      errorBtn.addEventListener('click', function (event) {
        event.preventDefault();
        event.stopPropagation();
        openErrorModal(project);
      });
      errorsCell.appendChild(errorBtn);
    } else {
      errorsCell.textContent = '—';
    }
    row.appendChild(errorsCell);

    var checked = element('td', project.checked_at ? new Date(project.checked_at).toLocaleString() : '—');
    checked.setAttribute('data-th', 'Último chequeo');
    row.appendChild(checked);

    return row;
  }

  function render(projects) {
    container.textContent = '';
    if (!projects.length) {
      container.appendChild(element('p', 'No hay proyectos activos.', 'text-body-secondary'));
      return;
    }
    var maxLatency = 0;
    projects.forEach(function (project) {
      if (project.latency_ms != null && project.latency_ms > maxLatency) maxLatency = project.latency_ms;
    });
    var table = element('table', null, 'table table-hover align-middle links');
    var head = element('thead');
    var header = element('tr');
    var columns = [
      { label: 'Proyecto', minWidth: '320px' },
      { label: 'Estado' },
      { label: 'Disponibilidad' },
      { label: 'Latencia' },
      { label: 'Errores', shrink: true },
      { label: 'Último chequeo' }
    ];
    columns.forEach(function (col) {
      var th = element('th', col.label);
      th.scope = 'col';
      if (col.minWidth) th.style.minWidth = col.minWidth;
      if (col.shrink) {
        th.style.width = '1%';
        th.style.whiteSpace = 'nowrap';
        th.style.textAlign = 'center';
      }
      header.appendChild(th);
    });
    head.appendChild(header);
    table.appendChild(head);
    var body = element('tbody');
    projects.forEach(function (project) { body.appendChild(unifiedRow(project, maxLatency)); });
    table.appendChild(body);
    container.appendChild(table);
  }

  function load() {
    clearTimeout(timer);
    fetch('/api/external-projects', { cache: 'no-store' })
      .then(function (response) {
        if (!response.ok) throw new Error('HTTP ' + response.status);
        return response.json();
      })
      .then(function (data) {
        render(data.projects);
        refreshMs = data.refresh_ms || 30000;
        error.hidden = !data.last_error;
        error.textContent = data.last_error ? 'Falló el último ciclo de comprobación: ' + data.last_error : '';
      })
      .catch(function () {
        error.hidden = false;
        error.textContent = 'No se pudo consultar el estado de los proyectos. Se reintentará.';
      })
      .finally(function () { timer = setTimeout(load, refreshMs); });
  }
  load();
})();
