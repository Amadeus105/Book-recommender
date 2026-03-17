export default function BookCard({ book, onClick }) {
  return (
    <div
      className='bg-white rounded-xl shadow hover:shadow-md cursor-pointer
                 transition-all p-4 flex gap-4'
      onClick={() => onClick(book)}
    >
      <img
        src={book.thumbnail || 'https://via.placeholder.com/80x120?text=No+Cover'}
        alt={book.title}
        className='w-16 h-24 object-cover rounded flex-shrink-0'
        onError={e => e.target.src = 'https://via.placeholder.com/80x120?text=No+Cover'}
      />
      <div className='flex-1 min-w-0'>
        <h3 className='font-semibold text-gray-900 truncate'>{book.title}</h3>
        <p className='text-sm text-indigo-600'>{book.authors}</p>
        <span className='inline-block mt-1 text-xs bg-indigo-50 text-indigo-700
                         px-2 py-0.5 rounded-full'>{book.categories}</span>
        <div className='flex items-center gap-2 mt-2'>
          <span className='text-yellow-500 text-sm'>★ {book.average_rating?.toFixed(1)}</span>
          <span className='text-xs text-gray-400'>{book.num_pages} pages</span>
        </div>
        <p className='text-xs text-gray-500 mt-1 line-clamp-2'>{book.description}</p>
      </div>
    </div>
  );
}
