// What is particular to Basecoat: where its rules go, its stylesheets and licences.
const STYLES = ['vega', 'nova', 'maia', 'lyra', 'mira', 'luma', 'sera', 'rhea'];

export const NOTICES = [
  { name: 'Basecoat', dir: 'basecoat-css', used: 'The stylesheets' },
  { name: 'Tailwind CSS', dir: 'tailwindcss', used: 'A part of the stylesheets of Basecoat' },
];

export const map = {
  light: ['html.light'],
  dark: ['html.dark', '.dark'],
  alias: {
    '.dropdown-menu > [data-popover]': '.x-menu',
    '.breadcrumb > ol': '.x-breadcrumb',
    '.breadcrumb a': '.x-breadcrumb-link',
  },
  map: {
    '.btn': ['.btn', '.-page'],
    '[data-variant]': ['.-button', '.btn-danger', '.-page'],
    '[data-variant="primary"]': '.btn-primary',
    '[data-variant="outline"]': ['.-button', '.-page-active'],
    '[data-variant="ghost"]': '.-page-ghost',
    '[data-variant="destructive"]': ['.btn-danger', '.-login-error'],
    '[data-size]': '.-page-number',
    '[data-size="icon"]': '.-page-number',
    '.input': ['.-input', '.-check'],
    '.textarea': '.-textarea',
    '.select': '.-select',
    '.label': ['.-label', '.-side-label', '.-check-label', 'form.form label'],
    '.card': '.-card',
    '.table': '.table',
    '.alert': '.-login-error',
    '.x-menu': '.dropdown-menu',
    '.x-breadcrumb': '.breadcrumb',
    '.x-breadcrumb-link': '.breadcrumb > li > a',
    '[aria-expanded="true"]': '.-toggle-open',
    '[aria-invalid="true"]': '.-invalid',
  },
};

export function sheets(read) {
  const { version } = JSON.parse(read('basecoat-css/package.json'));
  return STYLES.map((name) => ({
    name,
    title: `The style "${name}" of Basecoat ${version}`,
    source: read(`basecoat-css/dist/basecoat-${name}.cdn.css`),
  }));
}
