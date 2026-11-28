#!/usr/bin/env python3
"""Generate the Philokalia beginner source book for Readalong.

Run from the readalong project root:
    .venv/bin/python tools/make_philokalia_book.py
    .venv/bin/python build.py source/philokalia-beginner.json

Plain ASCII throughout: build.py sends paragraph text straight to edge-tts,
so accented letters, Greek characters and fancy punctuation would be read
aloud literally. This is a beginner reading path, not a replacement for the
primary texts or for guidance from a priest or spiritual director.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "source"
SOURCE.mkdir(exist_ok=True)


def ch(title, *paras):
    return {"title": title, "paragraphs": list(paras)}


BOOK = {
    "id": "philokalia-beginner",
    "title": "Philokalia for Beginners",
    "subtitle": "A read-along path from The Way of a Pilgrim to the volumes",
    "author": "Readalong Originals",
    "color": "#8a6d3b",
    "description": "A gentle starting path for readers of The Way of a Pilgrim: what the Philokalia is, why the pilgrim keeps referring to it, the Jesus Prayer, bridge books, and a simple thirty day plan.",
    "chapters": [
        ch("What the Philokalia Is",
           "The Philokalia is not one book in the usual sense. It is a collection, an anthology of writings by Christian ascetics and monks, mostly from the fourth to the fifteenth centuries. The name is Greek and means love of the beautiful, or love of what is excellent. In this tradition, beauty means a life shaped by virtue and prayer.",
           "The collection was gathered by Saint Macarius of Corinth and Saint Nicodemus the Holy Mountain, and published in 1782. A Church Slavonic version was prepared earlier by Saint Paisius Velichkovsky, and that version shaped Russian spiritual reading. The Way of a Pilgrim belongs to that world, which is why the pilgrim keeps turning to it.",
           "The standard English translation by Palmer, Sherrard and Ware runs to five volumes. Those volumes are not a course with week one, week two and week three. They are a library of short and long texts, arranged by the editors, with repeated themes. You can open them anywhere, but you will get more from them if you know where to start.",
           "Many of the writers were monks speaking to other monks. They assume a life of fasting, vigils, obedience and long hours of prayer. A beginner living an ordinary life should not try to copy every external detail. The underlying teaching, about attention, repentance and the prayer of the heart, can still be read slowly and applied gently.",
           "So treat the Philokalia as a great reading room rather than a novel. Pick one small text, sit with it, and let it question you. A page a day is enough. The aim is not to finish the set. The aim is to learn how to pray and how to notice the movements of your own heart."),
        ch("Why the Pilgrim Keeps Mentioning It",
           "The Way of a Pilgrim is a nineteenth century Russian book by an unknown author. It tells the story of a man who leaves home, wanders from place to place, and searches for a practical way to pray without ceasing. A chance meeting teaches him the Jesus Prayer, and the rest of the book follows what happens as that prayer takes root.",
           "The pilgrim is not reading the Philokalia for information. He is looking for a rule of life, a way to guard his attention and keep returning to God in the middle of ordinary days. The passages he hears about the prayer of the heart become a kind of map for him. That is why the same names and ideas keep surfacing.",
           "The core prayer is short: Lord Jesus Christ, Son of God, have mercy on me, a sinner. Some traditions use a slightly shorter form, but the meaning is the same. It is a prayer of faith, of repentance, and of trust in the name of Jesus. The pilgrim learns to say it with his lips, then with his mind, and eventually, as the texts describe it, with his heart.",
           "He also learns from an elder, a starets, who gives him a prayer rope and practical advice. The role of a teacher matters in this tradition. It is a warning against treating the advanced parts as a private experiment. Read the pilgrim as a story of formation, not as a set of instructions to copy in full.",
           "If your edition includes the sequel, The Pilgrim Continues His Way, read that too. It goes deeper into discernment, difficulties and the fruit of the prayer. Together the two books are the friendliest possible introduction to the world the Philokalia comes from."),
        ch("Before You Open the Five Volumes",
           "The most common beginner mistake is to start at volume one, page one, and try to read straight through. The Philokalia was not written for that. It is an anthology of advanced spiritual texts, often written in a monastic setting, and it repeats its themes from many angles. A straight line through it can feel like walking into a conversation already in progress.",
           "A better approach is to build a small bridge. Learn the Jesus Prayer first. Read a short book that selects and explains the material. Then go to the volumes with a question in mind, such as what does watchfulness mean, or how do I guard my heart. Let the question choose your reading.",
           "It also helps to read with a priest or spiritual director if you can. That does not mean you need permission for every page. It means that when a text describes an intense practice or an unusual experience, you have someone who can tell you what applies to you and what belongs to a different stage of life.",
           "Keep your ordinary duties in place. The Philokalia does not ask you to abandon work, family, sleep or exercise. In fact, the better reading of it makes you more faithful in the life you already have. If a practice makes you neglect your responsibilities, it is being read wrongly.",
           "Hold the external details lightly. Fasting, vigils and hours of stillness were part of the writers' world. The transferable part is the training of attention: noticing a thought, refusing to be carried by it, and returning to God with humility. That you can practise anywhere."),
        ch("Step One, Finish the Pilgrim",
           "If you are already reading The Way of a Pilgrim, finish it before going further. Let the story do its work. It gives the prayer a human face and shows that the teaching is meant for ordinary people, not only for learned theologians or perfect monks.",
           "As you read, notice three things. First, how the pilgrim receives the prayer. Second, how he keeps returning to it when his mind wanders. Third, what changes in him over time. Those three threads will make the Philokalia much easier to recognise later.",
           "Do not measure yourself by the number of repetitions he reports. The book is not a challenge to match his hours. It is a story about perseverance and mercy. A sincere prayer said for two minutes is a better beginning than a thousand forced words said to prove something.",
           "If you have the sequel, read it next. It is quieter and more discerning than the first book, and it deals honestly with confusion, consolation and dry periods. It also shows that the pilgrim keeps learning. That posture is more important than any technique he describes.",
           "Keep a notebook beside you. Write down one sentence that helps you and one question that bothers you. Those two lines will become your personal index when you later open the Philokalia."),
        ch("Step Two, Learn the Jesus Prayer",
           "The Jesus Prayer is the thread that runs through the pilgrim's story and through much of the Philokalia. The usual English form is Lord Jesus Christ, Son of God, have mercy on me, a sinner. It is short enough to carry all day and deep enough to return to for a lifetime.",
           "Start with the words, not with a method. Say them slowly once, then again. Notice that the prayer names Jesus, confesses him as Son of God, asks for mercy, and places you before him as a sinner. It is not a charm and not a way to force a feeling. It is a small act of faith repeated.",
           "A prayer rope can help you keep count, but you can also use your fingers or simply pray for a set time. Five minutes is plenty at first. When your mind wanders, come back. The return is not a failure. In this tradition, the returning is the practice.",
           "Kallistos Ware has a short book called The Jesus Prayer. It is a good, careful primer, and it gives the background without pushing you into advanced methods. The introduction to The Art of Prayer also gives a gentle overview.",
           "Be wary of any instruction that tells you to hunt for sensations, force the breath, or diagnose your own spiritual state. The fruit of the prayer is plain: more love, more patience, more honesty, more peace. If a method makes you anxious or proud, stop and seek advice."),
        ch("Step Three, Use a Bridge Book",
           "Before the five volumes, use a book that has already done the selecting for you. The Art of Prayer, compiled by Kadloubovsky and Palmer, is the usual recommendation. It gathers material from the Philokalia and related writers, arranges it by theme, and includes an introduction by Timothy Ware, better known as Kallistos Ware.",
           "Read it slowly, in order. The chapters move from ordinary prayer toward deeper questions, so the book acts like a guided tour. When a passage speaks to you, note which father it comes from. Later you can look that writer up in the volumes.",
           "A second bridge is Writings from the Philokalia on Prayer of the Heart, translated by the same two scholars. As the title suggests, it focuses on the exact subject the pilgrim cares about: prayer that reaches beyond the lips and mind into the heart. It is still serious reading, but it is more focused than the full anthology.",
           "There is also Early Writings from the Philokalia on Prayer of the Heart, which gathers earlier voices. You do not need both bridge books. Choose one and stay with it. Finishing a small book well is better than sampling five large ones.",
           "When a bridge book quotes a long passage, read the passage twice. The first reading is for sense. The second is for the sentence you need. Most of this literature is written to be chewed, not swallowed whole."),
        ch("Step Four, Enter the Volumes Slowly",
           "The English Philokalia in the Palmer, Sherrard and Ware translation is the standard complete version. It is five volumes, and it is not arranged as a beginner course. Think of it as a library of spiritual classics with an index, not a staircase you must climb in order.",
           "Start with a few pages a day. Read the contents page first and choose a short text on watchfulness, attention or prayer. Many readers find the short pieces attributed to Saint Diadochos of Photiki or Saint Hesychios the Priest a good entry point. They are brief, direct and close to the pilgrim's concerns.",
           "Use the index as a friend. Look up words like heart, attention, tears, humility and discernment. Follow one thread for a week rather than jumping every day. A small, repeated theme will teach you more than a rare tour of the whole set.",
           "Keep your notebook. Write the sentence that struck you, the word you did not understand, and one way you might live it that day. The point is not to write an essay. The point is to let the text land somewhere.",
           "It is fine to skip. Some passages assume a monastic routine or a stage of prayer that is not yours yet. Mark them and move on. The Philokalia is not an exam, and nobody is keeping score."),
        ch("What You Will Meet Inside",
           "Certain themes appear again and again. Watchfulness means keeping your attention awake, noticing what you are thinking and choosing what you agree with. Guarding the heart means protecting the inner place where love, fear, pride and mercy are formed.",
           "Repentance is not a mood of guilt. It is a turning of the whole person back toward God. Humility is not thinking badly of yourself. It is being truthful about yourself before God, without comparison and without display.",
           "Stillness, often called hesychia, is more than silence. It is a quieting of the whole person so prayer can be simple. The writers also speak of tears, not as a performance, but as a sign that the heart is softening.",
           "Discernment means learning to tell the difference between a thought that leads to peace and one that leads to agitation, pride or despair. The texts take thoughts seriously. They do not treat every inner voice as truth, and they do not treat every struggle as a disaster.",
           "You will also meet obedience, poverty, fasting and long vigils. Read those as part of a monastic setting. Ask what they teach about attachment and self-will, rather than trying to reproduce the outward form. The inner lesson travels better than the outer rule.",
           "Above all, you will meet the conviction that prayer changes attention. The aim is not to escape the world but to be present in it with a heart that is increasingly free and merciful."),
        ch("A Thirty Day Reading Path",
           "Here is a simple path you can actually follow. It is not an official plan, just a way to move from the pilgrim to the volumes without getting lost. Thirty days is enough to form a habit and too short to feel like a lifetime project.",
           "Days one through seven: finish The Way of a Pilgrim. If you have the sequel, read a chapter of it each evening after the first book. Keep the notebook going. Write one line each day about what the prayer is teaching you.",
           "Days eight through fourteen: read Kallistos Ware's short book on the Jesus Prayer, or the introduction and first part of The Art of Prayer. Practise the prayer for five minutes a day. Do not add techniques. Just say the words and return when you wander.",
           "Days fifteen through twenty one: read the rest of The Art of Prayer, or start Writings from the Philokalia on Prayer of the Heart. Choose one theme, such as watchfulness or humility, and let every reading feed that question.",
           "Days twenty two through thirty: open the Philokalia itself. Read two pages a day from a short text on prayer or attention. Look up one word in the index. Write one sentence in your notebook and one small way to live it. If a day is too busy, read one paragraph and keep the chain unbroken.",
           "At the end, review your notebook. You will probably find that the same few ideas kept returning. That is your real beginner path. Follow whatever is still alive for you, and let the rest wait."),
        ch("Reading Without Getting Hurt",
           "This literature is powerful and can be misread. The safest rule is to keep everything ordinary. Prayer should make you more loving, not more superior. If reading makes you harsh toward yourself or other people, close the book and take a walk.",
           "Do not copy extreme fasting, sleep deprivation or bodily disciplines from a book. Those belonged to a specific monastic context and often to experienced practitioners. For a beginner, regular meals, sleep, exercise and work are part of the foundation, not distractions from it.",
           "Be careful with instructions about breathing, the heart and inner sensations. The pilgrim's description of praying with the heart is not a demand to monitor your chest or force a special feeling. A simple, reverent repetition of the prayer is enough.",
           "If you have a history of anxiety, panic, trauma or serious mental health difficulty, seek advice before intensifying any contemplative practice. Spiritual reading should support your life, not destabilise it. There is no shame in asking for help.",
           "Talk to a priest or spiritual director when a passage confuses you, especially when it concerns obedience, discernment or unusual experiences. A good teacher will make you calmer and clearer, not more dependent or afraid.",
           "Finally, check the fruit. After a month of gentle reading and simple prayer, are you more patient in traffic, more honest in conversation, more willing to forgive? Those ordinary changes matter more than any dramatic experience."),
        ch("A One Page Rule",
           "If you want a rule you can keep on one card, make it this. Five minutes of the Jesus Prayer in the morning. One page of spiritual reading during the day. One sentence copied into a notebook. One small act of kindness before bed.",
           "The prayer gives the day a centre. The reading gives the mind something better than its usual noise. The sentence makes you slow down long enough to learn. The act of kindness keeps the reading from staying in your head.",
           "On a Sunday or a day off, look back. Which sentence stayed with you. Which act of kindness was hardest. Where did you notice pride, hurry or resentment. Write two lines. Do not turn the review into a report card.",
           "If you miss a day, begin again the next day. The tradition is full of returning. The pilgrim returns to the prayer, the mind returns to the heart, and the reader returns to the text. There is no need to make up lost time.",
           "When the Philokalia eventually becomes familiar, keep the same rule. A great book is not finished by speed. It is finished when its way of attention becomes yours, one ordinary day at a time."),
    ],
}


def main():
    path = SOURCE / f"{BOOK['id']}.json"
    path.write_text(json.dumps(BOOK, ensure_ascii=False, indent=2), encoding="utf-8")
    chapters = len(BOOK["chapters"])
    paras = sum(len(c["paragraphs"]) for c in BOOK["chapters"])
    words = sum(len(p.split()) for c in BOOK["chapters"] for p in c["paragraphs"])
    bad = sorted({ch for c in BOOK["chapters"] for p in c["paragraphs"]
                  for ch in p if ord(ch) > 127})
    print(f"{path.name}: {chapters} chapters, {paras} paragraphs, ~{words} words")
    print(f"non-ascii characters: {bad}")


if __name__ == "__main__":
    main()
