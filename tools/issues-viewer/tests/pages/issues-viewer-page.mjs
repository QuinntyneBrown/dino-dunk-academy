/** One row of the issue list. */
class IssueRow {
  constructor(root) {
    this.root = root;
    this.status = root.locator('.status');
  }

  open() {
    return this.root.click();
  }
}

export class IssuesViewerPage {
  constructor(page) {
    this.page = page;
    this.list = page.getByRole('complementary', { name: 'Issues' });
    this.rows = this.list.getByRole('listitem').getByRole('button');
    this.progress = this.list.getByRole('progressbar', { name: 'Slice completion' });
    this.stats = this.list.locator('#stats');
    this.brand = page.getByRole('banner');
    this.document = page.getByRole('main');
    this.documentPath = page.locator('#doc-path');
    this.backButton = page.getByRole('button', { name: 'Back to issue' });
    this.folderInput = page.getByLabel('Choose folder');
    this.canvas = page.locator('body');
  }

  goto(hash = '') {
    return this.page.goto('/' + hash);
  }

  row(name) {
    return new IssueRow(this.rows.filter({ hasText: name }));
  }

  heading(name) {
    return this.document.getByRole('heading', { name });
  }

  filterBy(status) {
    return this.list.getByRole('group', { name: 'Filter by status' }).getByRole('button', { name: status }).click();
  }

  hideEpics() {
    return this.list.getByLabel('Hide epics').check();
  }

  search(text) {
    return this.list.getByLabel('Search issues').fill(text);
  }

  openLink(name) {
    return this.document.getByRole('link', { name }).click();
  }

  switchTheme(to) {
    return this.page.getByRole('button', { name: `Switch to ${to} theme` }).click();
  }

  chooseFolder(path) {
    return this.folderInput.setInputFiles(path);
  }
}
