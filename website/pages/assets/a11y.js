(() => {
  "use strict";

  const mobile = window.matchMedia("(max-width: 76.1875em)");
  const specs = [
    {
      input: "__drawer",
      name: "Navigation",
      panel: ".md-sidebar--primary",
      toggle: 'label.md-header__button[for="__drawer"]',
      focus: ".md-sidebar--primary .md-nav__list a",
      mobileOnly: true,
    },
    {
      input: "__toc",
      name: "Table of contents",
      panel: ".md-sidebar--secondary",
      inert: ".md-sidebar--secondary .md-sidebar__inner",
      toggle: 'label.md-sidebar-button[for="__toc"]',
      focus: ".md-sidebar__inner .md-nav__list a",
      mobileOnly: true,
    },
  ];

  const entries = [];
  let openedByKeyboard = false;

  function entryFor(spec) {
    const input = document.getElementById(spec.input);
    const panel = document.querySelector(spec.panel);
    const toggle = document.querySelector(spec.toggle);
    if (!input || !panel || !toggle) return null;
    return {
      ...spec,
      input,
      panel,
      toggle,
      inertTarget: spec.inert ? document.querySelector(spec.inert) : panel,
    };
  }

  function sync(entry) {
    const open = entry.input.checked;
    entry.toggle.setAttribute("aria-expanded", String(open));
    const hide = !open && (!entry.mobileOnly || mobile.matches);
    (entry.inertTarget || entry.panel).inert = hide;
  }

  function close(entry, returnFocus) {
    if (!entry.input.checked) return false;
    entry.input.checked = false;
    entry.input.dispatchEvent(new Event("change", { bubbles: true }));
    if (returnFocus) entry.toggle.focus();
    return true;
  }

  for (const spec of specs) {
    const entry = entryFor(spec);
    if (!entry) continue;
    entries.push(entry);

    entry.toggle.setAttribute("role", "button");
    entry.toggle.setAttribute("tabindex", "0");
    entry.toggle.setAttribute("aria-controls", spec.input);
    if (!entry.toggle.hasAttribute("aria-label")) {
      entry.toggle.setAttribute("aria-label", spec.name);
    }

    entry.toggle.addEventListener("keydown", (event) => {
      if (event.key !== "Enter" && event.key !== " ") return;
      event.preventDefault();
      event.stopPropagation();
      openedByKeyboard = true;
      entry.toggle.click();
    });

    entry.input.addEventListener("change", () => {
      sync(entry);
      if (entry.input.checked && openedByKeyboard && entry.focus) {
        window.setTimeout(() => {
          const target = entry.panel.querySelector(entry.focus);
          if (target) target.focus();
          openedByKeyboard = false;
        }, 200);
      } else if (!entry.input.checked) {
        openedByKeyboard = false;
      }
    });

    sync(entry);
  }

  const searchToggle = document.querySelector(
    'label.md-header__button[for="__search"]',
  );
  let searchDialogObserver = null;

  function findSearchDialog() {
    for (const host of document.querySelectorAll("div")) {
      const dialog = host.shadowRoot && host.shadowRoot.querySelector("dialog");
      if (dialog) return dialog;
    }
    return null;
  }

  function watchSearch() {
    const dialog = findSearchDialog();
    if (!dialog) return;
    if (searchDialogObserver) searchDialogObserver.disconnect();
    const syncSearch = () => {
      const open = dialog.hasAttribute("open");
      document.body.classList.toggle("search-open", open);
      if (searchToggle) searchToggle.setAttribute("aria-expanded", String(open));
      if (!open && searchToggle) searchToggle.focus();
    };
    syncSearch();
    searchDialogObserver = new MutationObserver(syncSearch);
    searchDialogObserver.observe(dialog, {
      attributes: true,
      attributeFilter: ["open"],
    });
  }

  if (searchToggle) {
    searchToggle.setAttribute("role", "button");
    searchToggle.setAttribute("tabindex", "0");
        searchToggle.setAttribute("aria-controls", "__search");
    searchToggle.setAttribute("aria-expanded", "false");
    if (!searchToggle.hasAttribute("aria-label")) {
      searchToggle.setAttribute("aria-label", "Search");
    }

    searchToggle.addEventListener("keydown", (event) => {
      if (event.key !== "Enter" && event.key !== " ") return;
      event.preventDefault();
      event.stopPropagation();
      searchToggle.click();
    });

    searchToggle.addEventListener("click", () => {
      window.setTimeout(watchSearch, 300);
    });
  }

  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape") return;
    const dialog = findSearchDialog();
    if (dialog && dialog.hasAttribute("open")) {
      dialog.close();
      if (searchToggle) searchToggle.focus();
      event.preventDefault();
      return;
    }
    for (const entry of [...entries].reverse()) {
      if (close(entry, true)) {
        event.preventDefault();
        break;
      }
    }
  });

  mobile.addEventListener("change", () => {
    for (const entry of entries) sync(entry);
  });

  // Make runtime-generated scrollable table wrappers keyboard focusable.
  function fixScrollWraps() {
    for (const el of document.querySelectorAll(".md-typeset__scrollwrap")) {
      if (!el.hasAttribute("tabindex")) el.setAttribute("tabindex", "0");
    }
  }
  fixScrollWraps();
  const scrollWrapObserver = new MutationObserver(fixScrollWraps);
  scrollWrapObserver.observe(document.body, { childList: true, subtree: true });
})();
