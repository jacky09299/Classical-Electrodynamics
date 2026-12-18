'use strict';

const queryField = document.getElementById('catalog-query');
if (queryField) {
  queryField.closest('[data-catalog-search]').hidden = false;
  queryField.addEventListener('input', () => {
    const query = queryField.value.trim().toLocaleLowerCase();
    let count = 0;
    for (const group of document.querySelectorAll('[data-catalog-group]')) {
      const groupName = group.querySelector('h2').textContent;
      let groupCount = 0;
      for (const item of group.querySelectorAll('[data-catalog-item]')) {
        const section = item.closest('[data-catalog-section]');
        const sectionName = section ? section.querySelector('h3').textContent : '';
        const searchable = [groupName, sectionName, item.textContent].join(' ').toLocaleLowerCase();
        item.hidden = !searchable.includes(query);
        if (!item.hidden) groupCount += 1;
      }
      for (const section of group.querySelectorAll('[data-catalog-section]')) {
        section.hidden = !section.querySelector('[data-catalog-item]:not([hidden])');
      }
      group.hidden = groupCount === 0;
      count += groupCount;
    }
    document.getElementById('catalog-count').textContent = query ? `符合的文章共 ${count} 篇` : '';
  });
}

function openLinkedDetails() {
  const key = new URL(location.href).hash.slice(1);
  if (!key) return;
  let anchor;
  try { anchor = document.getElementById(decodeURIComponent(key)); } catch { return; }
  if (!anchor) return;
  for (let parent = anchor.closest('details'); parent; parent = parent.parentElement.closest('details')) {
    parent.open = true;
  }
  if (anchor.closest('details')) anchor.scrollIntoView();
}
window.addEventListener('hashchange', openLinkedDetails);
openLinkedDetails();
