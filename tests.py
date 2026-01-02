from main import BooksCollector
import pytest

class TestBooksCollector:

    def test_add_new_book_success(self, collector):
        collector.add_new_book('Бесы')
        assert 'Бесы' in collector.get_books_genre()
    
    @pytest.mark.parametrize('book_name', ['', 'B' * 41, 'B' * 42])
    def test_add_new_book_incorrect_name(self, collector, book_name):
        collector.add_new_book(book_name)
        assert len(collector.get_books_genre()) == 0

    def test_add_new_book_twice_unsuccess(self, collector):
        collector.add_new_book('Бесы')
        collector.add_new_book('Бесы')
        assert len(collector.get_books_genre()) == 1

    def test_new_book_has_no_genre(self, collector):
        collector.add_new_book('Бесы')
        assert collector.get_book_genre('Бесы') == ''

    @pytest.mark.parametrize('book_name, genre', [
        ['Звёздная бабочка', 'Фантастика'],
        ['Сияние', 'Ужасы'],
        ['Шерлок Холмс', 'Детективы'],
        ['Шрек', 'Мультфильмы'],
        ['Девнадцать стульев', 'Комедии']
        ])
    def test_set_book_genre_success(self, collector, book_name, genre):
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
        assert collector.get_book_genre(book_name) == genre

    def test_get_books_with_specific_genre(self, collector):
        collector.add_new_book('Звёздная бабочка')
        collector.add_new_book('Проект Аве Мария')

        collector.set_book_genre('Звёздная бабочка', 'Фантастика')
        collector.set_book_genre('Проект Аве Мария', 'Фантастика')

        assert collector.get_books_with_specific_genre('Фантастика') == ['Звёздная бабочка', 'Проект Аве Мария']

    def test_get_books_for_children(self, collector):
        collector.add_new_book('Сияние')
        collector.add_new_book('Винни Пух')

        collector.set_book_genre('Сияние', 'Ужасы')
        collector.set_book_genre('Винни Пух', 'Мультфильмы')

        assert collector.get_books_for_children() == ['Винни Пух']

    def test_add_book_in_favorites(self, collector):
        collector.add_new_book('Проект Аве Мария')
        collector.add_book_in_favorites('Проект Аве Мария')
        assert collector.get_list_of_favorites_books() == ['Проект Аве Мария']

    def test_add_book_in_favorites_twice_unsuccess(self, collector):
        collector.add_new_book('Проект Аве Мария')
        collector.add_book_in_favorites('Проект Аве Мария')
        collector.add_book_in_favorites('Проект Аве Мария')
        assert collector.get_list_of_favorites_books() == ['Проект Аве Мария']

    def test_delete_book_from_favorites(self, collector):
        collector.add_new_book('Проект Аве Мария')
        collector.add_book_in_favorites('Проект Аве Мария')
        collector.delete_book_from_favorites('Проект Аве Мария')
        assert collector.get_list_of_favorites_books() == []