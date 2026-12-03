# Local DD question source for the ProtoBowl server.
questions = []
current_category = ''
current_difficulty = ''
current_queue = []

fs = require 'fs'
path = require 'path'

listProps = (prop) ->
	result = {}
	result[q[prop]] = 1 for q in questions when q[prop]?
	Object.keys result

category_matches = (question, selected) ->
	return true unless selected
	if typeof selected is 'object'
		return (selected[question.category] or 0) > 0
	return question.category is selected or question.category.indexOf(selected + ' / ') is 0

filterQuestions = (diff, cat) ->
	questions.filter (q) ->
		return false if diff and q.difficulty isnt String(diff)
		return false unless category_matches q, cat
		true

fisher_yates = (i) ->
	return [] if i is 0
	arr = [0...i]
	while --i
		j = Math.floor(Math.random() * (i+1))
		[arr[i], arr[j]] = [arr[j], arr[i]]
	arr

initialize_remote = (cb) ->
	filename = path.resolve(process.cwd(), 'data/dd-questions.jsonl')
	try
		data = fs.readFileSync filename, 'utf8'
		questions = (JSON.parse(line) for line in data.split(/\r?\n/) when line.trim())
		console.log "loaded #{questions.length} Disease Detectives questions"
		cb?()
	catch error
		console.error "Could not load DD question bank at #{filename}", error
		cb?(error)

handle_report = (data) -> console.log data
get_types = -> ['qb']
count_questions = (type, diff, cat, cb) -> cb filterQuestions(diff, cat).length
get_categories = (type) -> listProps('category')
get_difficulties = (type) -> listProps('difficulty')
get_parameters = (type, difficulty, cb) -> cb get_difficulties(), get_categories()
get_by_id = (id, cb) -> cb questions.find((q) -> q.qid is id) or null

get_question = (type, diff, cat, cb) ->
	if diff is current_difficulty and cat is current_category and current_queue.length > 0
		cb current_queue.shift()
	else
		current_difficulty = diff
		current_category = cat
		filtered = filterQuestions(diff, cat)
		current_queue = (filtered[index] for index in fisher_yates(filtered.length))
		cb current_queue.shift()

exports.get_by_id = get_by_id
exports.get_question = get_question
exports.count_questions = count_questions
exports.get_categories = get_categories
exports.get_difficulties = get_difficulties
exports.get_parameters = get_parameters
exports.get_types = get_types
exports.initialize_remote = initialize_remote
exports.handle_report = handle_report
exports.ready = (fn) -> fn()

generate_hmac = (cookie_base) ->
	cookie_secret = process.env.COOKIE_SECRET or 'change this before production'
	sha1(cookie_secret + sha1(sha1(cookie_base) + sha1(cookie_secret)))

sha1 = (text) ->
	crypto = require 'crypto'
	hash = crypto.createHash 'sha1'
	hash.update text + ''
	hash.digest 'hex'

exports.secure_cookie = (data) ->
	cookie_base = encodeURIComponent JSON.stringify(data)
	generate_hmac(cookie_base) + '&' + cookie_base

exports.parse_cookie = (string) ->
	try
		[pseudo_hmac, cookie_base] = string.split '&'
		return JSON.parse(decodeURIComponent(cookie_base)) if generate_hmac(cookie_base) is pseudo_hmac
	catch error
	return null
