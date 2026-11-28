import sqlite3

from flask import (
    Blueprint, flash, g, redirect, render_template, request, url_for
)
from werkzeug.exceptions import abort

from flaskr.auth import login_required
from flaskr.db import get_db

bp = Blueprint('blog', __name__)

@bp.route('/')
def index():
    db = get_db()
    q = request.args.get('q', '')
    sort = request.args.get('sort', 'desc')

    query = 'SELECT p.id, title, body, created, author_id, username, tags,'
    query += ' (SELECT COUNT(*) FROM likes l WHERE l.post_id = p.id) AS like_count'
    query += ' FROM post p JOIN user u ON p.author_id = u.id'

    params = []
    if q:
        query += ' WHERE p.title LIKE ?'
        params.append(f'%{q}%')
    if sort == 'asc':
        query += ' ORDER BY p.created ASC'
    else:
        query += ' ORDER BY p.created DESC'

    posts = db.execute(query, params).fetchall()
    return render_template('blog/index.html', posts=posts)

@bp.route('/create', methods=('GET', 'POST'))
@login_required
def create():
    if request.method == 'POST':
        title = request.form['title']
        body = request.form['body']
        tags = request.form.get('tags', '')
        clean_tags = ",".join([t.strip() for t in tags.split(',') if t.strip()])
        error = None

        if not title:
            error = 'Title is required.'

        if error is not None:
            flash(error, 'error')
        else:
            db = get_db()
            try:
                db.execute(
                    'INSERT INTO post (title, body, author_id, tags)'
                    ' VALUES (?, ?, ?, ?)',
                    (title, body, g.user['id'], clean_tags)
                )
                db.commit()
            except sqlite3.Error as e:
                flash(f"Database Error: {e}", 'error')
                return redirect(url_for('blog.create'))

            return redirect(url_for('blog.index'))

    return render_template('blog/create.html')

def get_post(id, check_author=True):
    post = get_db().execute(
        'SELECT p.id, title, body, created, author_id, username, tags'
        ' FROM post p JOIN user u ON p.author_id = u.id'
        ' WHERE p.id = ?',
        (id,)
    ).fetchone()

    if post is None:
        abort(404, f"Post id {id} doesn't exist.")

    if check_author and post['author_id'] != g.user['id']:
        abort(403)

    return post

@bp.route('/like/<int:id>', methods=('POST',))
@login_required
def like(id):
    db = get_db()
    try:
        db.execute(
            'INSERT OR IGNORE INTO likes (user_id, post_id) VALUES (?, ?)',
            (g.user['id'], id)
        )
        db.commit()
    except sqlite3.Error:
        pass
    return redirect(request.referrer or url_for('blog.index'))

@bp.route('/<int:id>/update', methods=('GET', 'POST'))
@login_required
def update(id):
    post = get_post(id)

    if request.method == 'POST':
        title = request.form['title']
        body = request.form['body']
        tags = request.form.get('tags', '')
        clean_tags = ",".join([t.strip() for t in tags.split(',') if t.strip()])
        error = None

        if not title:
            error = 'Title is required.'

        if error is not None:
            flash(error, 'error')
        else:
            db = get_db()
            db.execute(
                'UPDATE post SET title = ?, body = ?, tags = ?'
                ' WHERE id = ?',
                (title, body, clean_tags, id)
            )
            db.commit()
            return redirect(url_for('blog.index'))

    return render_template('blog/update.html', post=post)

@bp.route('/<int:id>/delete', methods=('POST',))
@login_required
def delete(id):
    get_post(id)
    db = get_db()
    db.execute('DELETE FROM likes WHERE post_id = ?', (id,))
    db.execute('DELETE FROM post WHERE id = ?', (id,))
    db.commit()
    return redirect(url_for('blog.index'))

@bp.route('/user/<username>')
def user(username):
    db = get_db()
    user_row = db.execute('SELECT * FROM user WHERE username = ?', (username,)).fetchone()
    if user_row is None:
        abort(404)
        
    posts = db.execute(
        'SELECT p.id, title, body, created, author_id, username, tags,'
        ' (SELECT COUNT(*) FROM likes l WHERE l.post_id = p.id) AS like_count'
        ' FROM post p JOIN user u ON p.author_id = u.id'
        ' WHERE p.author_id = ?'
        ' ORDER BY created DESC',
        (user_row['id'],)
    ).fetchall()
    
    return render_template('blog/user.html', posts=posts, profile_user=user_row)