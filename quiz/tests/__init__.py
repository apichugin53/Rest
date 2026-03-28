from quiz.models import Section, Article, Question


def create_sections(count):
    return [
        Section.objects.create(title=f'Section {i}', description=f'Section {i} description')
        for i in range(1, count + 1)
    ]


def create_articles(count, sections):
    return [
        Article.objects.create(title=f'Article {i}', body=f'Article {i} body', section=sections[j])
        for j in range(len(sections)) for i in range(1, count + 1)
    ]


def create_questions(count, articles):
    return [
        Question.objects.create(title=f'Q{i}', body=f'Question {i}', answer=f'Answer {i}', article=articles[j])
        for j in range(len(articles)) for i in range(1, count + 1)
    ]
