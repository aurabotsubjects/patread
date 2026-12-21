export const loadTexts = async id => (await fetch('content/' + id + '.json')).json();
