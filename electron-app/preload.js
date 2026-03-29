const { contextBridge } = require('electron');

contextBridge.exposeInMainWorld('electronAPI', {
  // Ici tu peux exposer des fonctions vers le rendu web si nécessaire.
});
