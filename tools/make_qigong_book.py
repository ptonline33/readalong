#!/usr/bin/env python3
"""Generate the Qi Gong source book for Readalong.

Run from the readalong project root:
    .venv/bin/python tools/make_qigong_book.py
    .venv/bin/python build.py source/qi-gong.json

Plain ASCII throughout: build.py sends paragraph text straight to edge-tts,
so Chinese characters, arrows and markdown would be read aloud literally.
Traditional concepts are presented as traditional frameworks, with honest
notes on what the research does and does not show.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "source"
SOURCE.mkdir(exist_ok=True)


def ch(title, *paras):
    return {"title": title, "paragraphs": list(paras)}


BOOK = {
    "id": "qi-gong",
    "title": "Qi Gong",
    "subtitle": "A plain-English guide to posture, breath, and attention",
    "author": "Readalong Originals",
    "color": "#3f9d8f",
    "description": "What qi gong actually is, where it came from, the three adjustments of body, breath, and mind, a short practice you can try, and an honest look at what the evidence supports and what it does not.",
    "chapters": [
        ch("What Qi Gong Is",
           "Qi gong is a Chinese practice that combines gentle movement, slow breathing, and focused attention. The name is made of two words. Gong means work, skill, or cultivated practice, the same word used in kung fu. Qi is a traditional Chinese idea, roughly translated as vital energy or breath. Put together, qi gong means work with qi, or the practice of cultivating it.",
           "It helps to know what qi gong is not. It is not a religion, not a martial art in the fighting sense, and not a medical treatment. It is closer to a family of exercises, similar in spirit to gentle stretching, balance training, and slow breathing with a meditative attitude. Many practices fit under the umbrella, from standing completely still to slow flowing sequences.",
           "Most forms share three things, often called the three adjustments. The first is adjusting the body: posture, alignment, and relaxation. The second is adjusting the breath: making it slow, quiet, and even. The third is adjusting the mind: settling attention and softening effort. A teacher might call these tiao shen, tiao xi, and tiao xin.",
           "That third adjustment is what separates qi gong from ordinary calisthenics. The movements are usually simple. What makes it distinctive is the quality of attention brought to them: unhurried, inward-looking, and attentive to sensation. In practice, the three adjustments are not separate steps. They happen at the same time.",
           "This book treats qi as a traditional explanatory framework rather than a measured physical substance. You do not have to believe in a subtle energy to practise. You can understand the same instructions in terms of posture, breathing rate, balance, and attention, and still get something useful out of them."),
        ch("Where It Came From",
           "Practices resembling qi gong go back a very long way in China. Ancient texts describe guiding and pulling, called daoyin, and breathing exercises called tuna. Archaeological finds include illustrated manuscripts of stretching and breathing routines from roughly two thousand years ago. The word qi gong itself is much more recent; it became common in the twentieth century as a name for a broad family of older practices.",
           "Several streams fed into it. Daoist traditions contributed ideas about vitality, stillness, and circulating breath. Buddhist meditation contributed ways of working with attention. Confucian and medical writing contributed frameworks of balance and health. Martial arts contributed standing postures and an emphasis on a relaxed, rooted body. Traditional Chinese medicine contributed the map of meridians and the idea of the dantian.",
           "In the twentieth century, these scattered practices were gathered, simplified, and standardised. Forms such as the Eight Pieces of Brocade, called baduanjin, were written down and taught widely in parks, clinics, and workplaces. That modern packaging is why qi gong can look like a single thing when it is really a family resemblance.",
           "It also spread well beyond China. Today it is practised in hospitals, community centres, and living rooms around the world, often with the religious language stripped out and the emphasis placed on gentle movement, breathing, and stress reduction. That translation is imperfect, but it has made the practice accessible to people who would never have encountered the older frameworks.",
           "Knowing the history matters because it explains why the same practice can be described in very different language. One teacher will talk about meridians and qi. Another will talk about the parasympathetic nervous system and interoception. Both may be giving you the same instruction: stand easy, breathe slowly, pay attention, and stop straining. Keep the instruction, and hold the explanations lightly."),
        ch("The First Adjustment: The Body",
           "Posture comes first. In most standing forms, the feet are about shoulder width apart, the knees are soft rather than locked, and the weight settles toward the centre of the feet. The spine is long but not rigid. The shoulders drop, the chest softens, and the jaw and tongue relax. The hands may rest by the sides or be held in front of the torso.",
           "A key word is song, often translated as release or relaxed looseness. It does not mean collapsed. Think of a heavy coat hanging from a hanger. The skeleton holds you up so the muscles do not have to grip. The arms feel supported, the belly is soft, and the breath can move low in the torso.",
           "Alignment is worth checking in a mirror at first. Ears over shoulders, shoulders over hips, hips over heels. Knees track over the feet rather than collapsing inward. If standing is uncomfortable, sit on a chair with both feet flat and the back upright but not stiff. Almost every qi gong form has a seated version.",
           "Stillness is the simplest form, and it is harder than it sounds. Within a minute or two, most people notice small swaying, itching, wandering thoughts, and a urge to fidget. That is normal, not failure. The practice is noticing and gently returning, again and again. Each return is a repetition, in the same way a bicep curl is a repetition.",
           "Start small. Two or three minutes is enough for a first week. Build toward ten or fifteen. Some discomfort from unaccustomed stillness is ordinary; sharp pain, numbness, dizziness, or breathlessness is a signal to stop, sit down, and adjust. Nothing in qi gong should involve forcing a stretch, locking a joint, or pushing through pain.",
           "A useful check is whether you can breathe quietly and speak in a normal voice while holding the posture. If you have to hold your breath or clench to maintain it, you are working too hard. Ease is the training, not a reward for finishing. The posture is a place to practise less effort, not more."),
        ch("The Second Adjustment: The Breath",
           "Breathing instructions in qi gong are mostly about making the breath slow, low, quiet, and even. The most common is often called abdominal or diaphragmatic breathing: on the inhale the lower ribs widen and the belly gently moves out; on the exhale it softly falls back. The shoulders stay still. Nothing is pushed.",
           "A simple rhythm is four counts in and six counts out, through the nose if that is comfortable. Longer exhales tend to feel settling, and a rate near six breaths a minute is close to the pace many relaxation and coherence breathing protocols use. You do not need to count precisely. Slow and comfortable beats slow and strained every time.",
           "Some traditions use reverse breathing, where the abdomen draws in slightly on the inhale. It is an advanced technique and is not needed for a beginner practice. If a method makes you dizzy, tingling, or anxious, return to ordinary easy breathing. Hyperventilation is not a sign of progress.",
           "Why slow breathing may help is fairly ordinary physiology. Long exhales are associated with a shift toward parasympathetic activity: heart rate eases, muscle tension drops, and attention has something steady to rest on. That is a plausible mechanism for feeling calmer, and it does not require any claim about a subtle energy.",
           "Do not try to make the breath silent by force. Quiet comes from relaxation, not from holding the throat tight. Breathe through the nose if you can; through the mouth if you need to. If you have a respiratory or cardiovascular condition, keep the breath easy and follow your clinician's advice rather than any breathing rule in a book.",
           "A short practice: sit or stand easy, one hand on the belly, one on the chest. Let the lower hand move a little more than the upper. Breathe in for about four, out for about six, for two minutes. Then stop counting and simply notice the breath for another minute. That is a complete breathing session."),
        ch("The Third Adjustment: Attention",
           "Mind is the least visible adjustment and often the hardest. The instruction is usually to place attention somewhere specific: the soles of the feet, the lower belly, the movement of the hands, or the sensation of breathing. When attention wanders, you bring it back without scolding yourself.",
           "That returning is the actual training. It is easy to mistake a busy mind for a failed session. A session full of distractions and fifty gentle returns is not worse than a quiet one. It may be more useful, because each return is a rep.",
           "Some teachers describe intention leading the movement, phrased as the mind directing the qi. Stripped of the traditional language, this is a cue to move deliberately and attend to what you feel. It is not a demand to visualise anything vividly or to produce a special sensation.",
           "Sensations do show up: warmth, tingling, heaviness, a sense of the body being larger or smaller than usual, mild trembling in the legs during standing practice. These are common and usually benign. Attention amplifies ordinary interoception. Warmth and tingling can come from stillness, changes in blood flow, and increased notice of normal body signals.",
           "Treat them as interesting feedback, not a scoreboard. Chasing a sensation tends to create tension, which works against the whole point of the practice. If a sensation is unpleasant or frightening, open the eyes, move, and stop. Calm and ordinary is a good outcome.",
           "A useful framing: the three adjustments are three ways of doing one thing, which is reducing unnecessary effort. The body stops bracing, the breath stops hurrying, and attention stops chasing. Practised together, they produce a state that most people recognise as settled and clear rather than excited."),
        ch("Standing Practice",
           "Zhan zhuang means standing like a post. It is one of the simplest qi gong forms and one of the most demanding. You stand still with the knees slightly bent, the spine upright, arms rounded as if holding a large ball in front of the chest, and the whole body as relaxed as it can be while still holding shape.",
           "Two minutes is plenty to begin. Expect the thighs to warm and perhaps tremble. That is muscle endurance work, not a mystical event, and it fades with consistent practice. Keep the knees soft and never let them travel past the toes. If knees complain, stand taller and reduce the bend.",
           "A common posture holds the hands at chest height, palms facing the body, fingers spaced and slightly curved. Others rest the hands lower, near the belly. The exact shape varies by school. What matters is that the shoulders are not lifting and the arms feel supported.",
           "During standing, let the breath find its own slow rhythm and rest attention on the soles of the feet or the contact of the feet with the floor. Each time the mind wanders, come back to that contact. There is nothing else to do.",
           "Finish slowly. Lower the arms, straighten the knees gradually, and walk a few steps before sitting down. Standing abruptly or standing up fast after a long still practice can make you light-headed.",
           "Standing is optional. If it does not suit your body, seated stillness works the same three adjustments. The value is not in the shape of the posture but in the combination of ease, slow breath, and steady attention. Choose the version you can actually repeat."),
        ch("Moving Forms",
           "Moving qi gong is usually a short sequence of slow, repeated movements. The best known is baduanjin, the Eight Pieces of Brocade: eight simple actions with names like holding up the heavens, drawing the bow, and separating heaven and earth. A full round takes roughly ten minutes.",
           "The movements are gentle and symmetrical. They involve reaching, turning the torso, shifting weight, and lightly stretching the sides and back. Nothing is fast, nothing is forced, and the breath is coordinated loosely with the movement rather than counted out loud.",
           "Tai chi is a close cousin but not the same thing. Tai chi is a longer, choreographed martial form with steps and transitions. Qi gong is generally simpler, often repeated on the spot, and more explicitly organised around breath and health. Many people practise both.",
           "A sample movement: stand with feet shoulder width. On an easy inhale, raise both hands slowly in front of you to chest height, palms up, as if lifting something light. On a slow exhale, turn the palms down and lower them. Repeat six to ten times, moving at the speed of the breath.",
           "Repetition is deliberate. It gives attention something small to track and lets the body settle into a rhythm. You are not trying to get a workout in the usual sense; you are practising smooth, unhurried coordination.",
           "Keep the range modest. If a movement pinches a shoulder or tweaks a back, make it smaller. The instruction to move from the centre, common in these forms, is a cue to let the torso and hips lead rather than yanking with the arms. Small and easy is correct form."),
        ch("Meridians and Dantian",
           "A traditional Chinese medicine map describes qi moving through channels called meridians, roughly paired with organ names. Qi gong instructions often refer to these channels and to three centres called dantian: lower, in the abdomen; middle, at the chest; and upper, at the head.",
           "The lower dantian is the one most often used as a point of attention, a couple of inches below the navel and inside the body. In practice, resting attention there is a way to settle the mind low in the torso and to encourage the belly to soften on the inhale.",
           "It is worth being clear: meridians are not anatomical structures that dissection has found. They are a traditional explanatory model, useful within its own system, and not a description of tubes carrying a measurable fluid. You can follow the instructions without accepting the model literally.",
           "Some forms describe circulating attention around a loop called the microcosmic orbit, up the spine and down the front of the torso. Again, treat this as a guided attention exercise. It is essentially a slow body scan with a route.",
           "This honesty should cut both ways. Traditional models are not physics, but that does not make the practice empty. Posture, slow breathing, balance, and sustained attention are real ingredients with real effects. The map is a way of organising them, not a claim that needs to be proved.",
           "If a teacher insists that a practice cures disease, demands absolute belief, or discourages medical care, that is a warning sign. A good teacher is comfortable with you asking what is traditional framing and what is observable."),
        ch("A Ten Minute Practice",
           "Here is a complete short session you can do standing or seated. Nothing here requires special clothing, equipment, or belief. Set a timer so you are not watching the clock.",
           "Minute one: settle. Stand or sit with the spine long, shoulders down, jaw loose, feet supported. Let a few breaths come and go without changing them. Notice the contact points with the floor or the chair.",
           "Minutes two and three: breathe. In for about four, out for about six, easy and quiet, with the belly soft. If counting makes you tense, drop the count and simply let the exhale be a little longer than the inhale.",
           "Minutes four through seven: move. Raise and lower the arms with the breath six to ten times. Then gently turn the torso from side to side, letting the arms follow loosely, six times each way. Keep every movement smaller than you think it should be.",
           "Minutes eight and nine: stand or sit still. Hands resting near the lower belly. Attention on the soles of the feet or the rise and fall of the breath. Each wandering thought is a cue to return, not a mistake.",
           "Minute ten: close. Rub the palms together until warm, place them lightly over the eyes for a breath, then lower them. Walk a few slow steps before returning to your day. That is the whole practice.",
           "Stop at any point if you feel dizzy, short of breath, or unwell. Sit down. Skip anything that hurts. There is no virtue in finishing a round. Consistency over weeks matters far more than any single session."),
        ch("What It Can and Cannot Do",
           "Research on qi gong and related mind body practices has grown, and the broad picture is modest but reasonably consistent. Trials and reviews report small improvements in perceived stress, sleep quality, balance, mood, and some measures of blood pressure and chronic pain in certain groups.",
           "The evidence has real limits. Studies are often small, use different forms and different comparison groups, and can be hard to blind. Placebo effects, expectation, gentle movement, social contact, and simply taking ten quiet minutes all contribute. It is genuinely hard to isolate a specific qi gong ingredient.",
           "So the honest claim is about low risk relaxation and gentle activity, not about curing disease. Qi gong is not a replacement for medical care, medication, physical therapy, or mental health treatment. It can sit alongside them.",
           "Check with a clinician first if you are pregnant, have unstable cardiovascular disease, a history of fainting or severe dizziness, a recent surgery or fracture, significant joint problems, or a condition where intense breath focus is difficult. A qualified teacher can adapt or omit movements.",
           "Be sceptical of dramatic claims: that a practice detoxifies organs, guarantees healing, or replaces conventional treatment. Be equally sceptical of the idea that it is worthless because qi has not been measured. The useful question is simpler: does a small, quiet, repeatable practice leave you feeling steadier?",
           "Track it honestly. After two weeks of ten minutes a day, note sleep, tension, mood, and balance in a line or two. If nothing changes, stop, or try a different form. There is no obligation to keep a practice that does not serve you."),
        ch("Making It a Habit",
           "Qi gong rewards frequency far more than duration. Ten minutes most days beats an hour once a week. Attach it to something already fixed: after brushing your teeth, before the first coffee, or at the end of the workday.",
           "Keep a record of sessions, not performance. A simple tick on a calendar is enough. Mark the day, not how calm or skilled you felt. Judging each session tends to turn a quiet practice into another thing to succeed at.",
           "Expect ordinary obstacles: a busy mind, skipped days, mild impatience, and the feeling that nothing is happening. None of these mean it is failing. The practice is the repetition of returning, including the return after a week away.",
           "Learning from a teacher helps, especially for alignment and for adapting forms to your body. Look for someone who explains plainly, accepts questions, encourages medical care where appropriate, and does not make grand promises. Many community and clinical programmes offer beginner courses.",
           "You can also practise from a book or a recording. Start with the ten minute session in the previous chapter, keep the three adjustments in mind, and adjust freely. Ease, slow breath, and steady attention are the whole method.",
           "The most useful attitude is a light one. Qi gong is not a test, a treatment, or a mystic attainment. It is a few quiet minutes of standing or moving with less effort than usual. Done regularly, that small thing is often enough."),
    ],
}


def main():
    path = SOURCE / f"{BOOK['id']}.json"
    path.write_text(json.dumps(BOOK, ensure_ascii=False, indent=2), encoding="utf-8")
    chapters = len(BOOK["chapters"])
    paras = sum(len(c["paragraphs"]) for c in BOOK["chapters"])
    words = sum(len(p.split()) for c in BOOK["chapters"] for p in c["paragraphs"])
    print(f"{path.name}: {chapters} chapters, {paras} paragraphs, ~{words} words")


if __name__ == "__main__":
    main()
