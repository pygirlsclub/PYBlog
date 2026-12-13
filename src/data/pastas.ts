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

export const pastas: Pasta[] = [
	{
		nome: 'E-books',
		icone: 'coracao',
		arquivos: [
			{
	nome: 'Meu e-book',
	endereco: '/downloads/ebooks/meu-ebook.pdf',
	tipo: 'nota',
},
		],
	},
	{
		nome: 'Fotos',
		icone: 'estrela-ciano',
		arquivos: [],
	},
	{
		nome: 'Wallpapers',
		icone: 'estrela-lilas',
		arquivos: [],
	},
];