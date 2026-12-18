window.MathJax = {
  tex: {
    inlineMath: [['\\(', '\\)']],
    displayMath: [['\\[', '\\]']],
    packages: {'[-]': ['require', 'autoload', 'html']},
    processEnvironments: false,
    processRefs: false
  },
  svg: {fontCache: 'local'},
  options: {
    enableMenu: false,
    ignoreHtmlClass: '.*|',
    processHtmlClass: 'arithmatex'
  }
};
