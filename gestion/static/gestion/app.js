/* ==========================================================================
   PPD Digital — Interactions front-end (JS pur, aucune dépendance)
   ========================================================================== */

(function () {
  "use strict";

  var CLE_STOCKAGE = "ppd-sidebar-reduite";

  /* -------------------- Sidebar rétractable -------------------- */
  function initSidebar() {
    let sidebar = document.querySelector(".sidebar");
    let bouton = document.getElementById("btn-sidebar");
    if (!sidebar || !bouton) return;

    var reduite = localStorage.getItem(CLE_STOCKAGE) === "1";
    if (reduite) sidebar.classList.add("reduite");
    bouton.setAttribute("aria-expanded", String(!reduite));

    bouton.addEventListener("click", function () {
      var estReduite = sidebar.classList.toggle("reduite");
      localStorage.setItem(CLE_STOCKAGE, estReduite ? "1" : "0");
      bouton.setAttribute("aria-expanded", String(!estReduite));
    });
  }

  /* -------------------- Thème (Clair/Sombre) -------------------- */
  function initTheme() {
    var themeToggle = document.getElementById("btn-theme");
    if (!themeToggle) return;

    var root = document.documentElement;
    var themeStocke = localStorage.getItem("ppd-theme");

    // Initialize the root data-theme attribute if there is a saved one.
    // If not, we don't set it initially so it falls back to the CSS @media logic, 
    // but the icon still needs to reflect the current state.
    if (themeStocke) {
      root.setAttribute("data-theme", themeStocke);
    }

    function MAJIcone() {
      // Determine effective theme
      var hasDataTheme = root.hasAttribute("data-theme");
      var themeActuel = hasDataTheme 
          ? root.getAttribute("data-theme") 
          : (window.matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark");
      
      // Update icon: show moon when light theme (to switch to dark), sun when dark theme
      themeToggle.innerHTML = themeActuel === "light" ? "&#9789;" : "&#9728;";
    }
    
    MAJIcone();

    themeToggle.addEventListener("click", function () {
      var themeActuel = root.getAttribute("data-theme");
      if (!themeActuel) {
        themeActuel = window.matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark";
      }
      var nouveauTheme = themeActuel === "light" ? "dark" : "light";
      root.setAttribute("data-theme", nouveauTheme);
      localStorage.setItem("ppd-theme", nouveauTheme);
      MAJIcone();
    });
  }

  /* -------------------- Compteurs animés (dashboard) -------------------- */
  function animerCompteur(element) {
    let cible = parseFloat(element.getAttribute("data-compte"));
    if (isNaN(cible)) return;

    let reduireMouvement = window.matchMedia(
      "(prefers-reduced-motion: reduce)",
    ).matches;
    if (reduireMouvement) {
      element.textContent = formatNombre(cible, element);
      return;
    }

    let duree = 900;
    let depart = null;
    var estDecimal = cible % 1 !== 0;

    function etape(horodatage) {
      if (!depart) depart = horodatage;
      var progres = Math.min((horodatage - depart) / duree, 1);
      var facilite = 1 - Math.pow(1 - progres, 3); // easeOutCubic
      var valeurActuelle = cible * facilite;
      element.textContent = formatNombre(
        estDecimal ? valeurActuelle : Math.round(valeurActuelle),
        element,
      );
      if (progres < 1) {
        requestAnimationFrame(etape);
      } else {
        element.textContent = formatNombre(cible, element);
      }
    }
    requestAnimationFrame(etape);
  }

  function formatNombre(valeur, element) {
    var suffixe = element.getAttribute("data-suffixe") || "";
    if (element.getAttribute("data-decimal") === "1") {
      return valeur.toFixed(2) + suffixe;
    }
    return Math.round(valeur) + suffixe;
  }

  function initCompteurs() {
    var elements = document.querySelectorAll("[data-compte]");
    elements.forEach(function (el) {
      animerCompteur(el);
    });
  }

  /* -------------------- Effacement auto des messages -------------------- */
  function initMessages() {
    var messages = document.querySelectorAll(".message");
    messages.forEach(function (msg) {
      setTimeout(function () {
        msg.style.transition = "opacity 0.4s ease, transform 0.4s ease";
        msg.style.opacity = "0";
        msg.style.transform = "translateY(-6px)";
        setTimeout(function () {
          msg.remove();
        }, 400);
      }, 4000);
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initTheme();
    initSidebar();
    initCompteurs();
    initMessages();
  });
})();
