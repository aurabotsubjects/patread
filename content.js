export const loadTexts = async id => (await fetch('content/' + id + '.json')).json();

// Key words are written **like this** in the content files and shown in bold.
export const bold = s => s.replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');
