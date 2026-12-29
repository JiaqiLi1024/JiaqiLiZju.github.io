const menu = document.querySelector('.menu')
const bar = document.querySelector('header')
function toggleMenu(open) {
  menu.setAttribute('aria-expanded', String(open))
  bar.classList.toggle('open', open)
}
menu.onclick = () => toggleMenu(!bar.classList.contains('open'))
document.addEventListener('click', e => {
  if (!menu.contains(e.target)) toggleMenu(false)
})
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && bar.classList.contains('open')) {
    toggleMenu(false)
    menu.focus()
  }
})
const language = document.querySelector('.lang')
const alternate = language.href
function syncSection() {
  const hash = location.hash
  language.href = alternate + (document.getElementById(hash.slice(1)) ? hash : '')
}
syncSection()
window.addEventListener('hashchange', syncSection)
const filters = document.querySelectorAll('[data-filter]')
filters.forEach(btn => btn.onclick = () => {
  filters.forEach(f => f.setAttribute('aria-pressed', String(f === btn)))
  document.querySelectorAll('.paper').forEach(row => {
    row.hidden = btn.dataset.filter !== 'all' && btn.dataset.filter !== row.dataset.kind
  })
})
