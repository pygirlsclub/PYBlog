import fs from 'node:fs';
import path from 'node:path';

export type Arquivo = {
	nome: string;
	endereco: string;
	tipo?: 'nota' | 'foto';
};

export type Pasta = {
	nome: string;
	icone: 'coracao' | 'estrela-ciano' | 'estrela-lilas';
	arquivos: Arquivo[];
};

const EXTENSOES_DE_IMAGEM = ['.jpg', '.jpeg', '.png', '.webp', '.gif'];

// 'neon-rosa.jpg' vira 'Neon rosa'
function nomeBonito(nomeDoArquivo: string): string {
	const semExtensao = nomeDoArquivo.replace(/\.[^.]+$/, '');
	const comEspacos = semExtensao.replace(/[-_]+/g, ' ').trim();
	return comEspacos.charAt(0).toUpperCase() + comEspacos.slice(1);
}

// lê todos os arquivos de public/downloads/<subpasta>
function lerPasta(subpasta: string): Arquivo[] {
	const caminhoDaPasta = path.join(process.cwd(), 'public', 'downloads', subpasta);
	if (!fs.existsSync(caminhoDaPasta)) return [];

	return fs
		.readdirSync(caminhoDaPasta)
		.filter((nome) => !nome.startsWith('.'))
		.sort((a, b) => a.localeCompare(b, 'pt-BR', { numeric: true }))
		.map((nome) => {
			const extensao = path.extname(nome).toLowerCase();
			return {
				nome: nomeBonito(nome),
				endereco: `/downloads/${subpasta}/${encodeURIComponent(nome)}`,
				tipo: (EXTENSOES_DE_IMAGEM.includes(extensao) ? 'foto' : 'nota') as 'foto' | 'nota',
			};
		});
}

export const pastas: Pasta[] = [
	{ nome: 'E-books', icone: 'coracao', arquivos: lerPasta('ebooks') },
	{ nome: 'Fotos', icone: 'estrela-ciano', arquivos: lerPasta('fotos') },
	{ nome: 'Wallpapers', icone: 'estrela-lilas', arquivos: lerPasta('wallpapers') },
];