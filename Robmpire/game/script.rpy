# Define characters
define Kael = Character("Kael Voss", color="#FF0000")
define Marcus = Character("Marcus", color="#00FF00")
define Leo = Character("Leo", color="#00BFFF")
define damon = Character("???", color="#b560ee")
image bg bank_night = "bank_night.png"
image bg roof_top = "roof_top.png"
image bg alley_escape = "alley_escape.png"
image bg woods_dark = "woods_dark.png"
image bg dark_bloody_woods = "dark_bloody_woods.png"
image kael = "images/kael.png"
image leo = "images/Leo.png"
image marcus = "images/marcus.png"
image damon = "images/damon.png"
image kael_intro = "images/kael_intro.png"
image marcus_intro = "images/marcus_intro.png"
image leo_intro = "images/leo_intro.png"
image bg star_wars = "images/star_wars.png"
image bg police_school = "images/police_school.png"
image bg jail_kael = "images/jail_kael.jpg"
image bg kael_parents = "images/kael_parents.jpg"
image bg kael_drugs = "images/kael_drugs.jpg"
init:
    style robmpire_title is default
    style robmpire_title:
        size 100
        font "fonts/Vampire_games.ttf"
        color "#ae0000"
        outlines [(2, "#000000", 0, 0)]



# Start the game
label start:
    scene black
    show text "⚠️ Content Warning:\n\nThis game contains themes of violence, horror, and disturbing imagery.\n\nIt is intended for mature audiences only Viewer discretion is advised." at truecenter with dissolve

    pause 4  # Display for 4 seconds
    hide text with dissolve

play music "audio/BMF-_feat.-asaratiii_.ogg" volume 1.0 loop
show kael_intro
"Kael Voss — The mastermind. Cold. Calculated. Desperate for one last score, although kael was a troublemaker back in high school but he still had a change of heart."

scene bg star_wars with fade 
play sound "audio/laser.wav" volume 1.0
"kael use to be a fan of star wars back in high school" 

scene bg police_school with fade
play sound "audio/sirens.wav" volume 1.0 
"however due to his school suspension kael got suspended for shooting a kid in the stomach, the kid died in critial condition, leaving everyone hating kael"

scene bg jail_kael with fade
play sound "audio/keysaway.ogg" volume 1.0
"kael ended up going to jail as a kid when he was 15 and was later charged as an adult"

scene bg kael_parents with fade 
"2 years later after he came out kael was kicked out of his parents house by the age of 17"

scene bg kael_drugs with fade
"at 17 after he was kicked he started selling drugs and working with a small gang"

hide kael_intro
show marcus_intro
"Marcus — The skeptic. Nervous energy. Always watching over his shoulder."

scene bg marcus_graduated with fade
"Marcus graduated top of his class. Everyone thought he was going places… music, maybe even fame. his stage name use to be the mc'yac."

"Marcus tried to sell his music"

scene bg marcus_room with fade
"But the music stopped after the accident. He never played again after that night."

scene bg flashback_crimson with dissolve
"A girl went missing after his last show. Rumors said he was obsessed. He said she was his 'muse."
scene bg marcus_news with dissolve
"some even said that she was murdered."

scene bg marcus_paranoia with fade
"Marcus hasn't been the same since. He swears he hears her voice through the speakers when he's alone."
show leo_intro
"Leo — The loud one. Loyal. Wild card of the crew."
"Leo was always a fan of horror movies in high school everytime he would go watch a new jawbreaker in theaters"


scene black with fade
play sound "audio/bass_hit.wav" volume 1.0

show text "ROBMPIRE" at truecenter with dissolve
pause 5
hide text with fade



scene bg bank_enterance with fade
show kael 
Kael "alright it's time to enter the bank we go in there and not kill a civilian at all if I see one of you guys do that this mission is screwed"
show leo at right 
Leo "ok I'll try not to"
show marcus
hide kael
hide leo
Marcus "alright Kael I won't"
hide marcus
show kael
scene bg inside_the_bank with fade
play sound "audio/rapid_gunfire.wav" volume 1.0
Kael "alright I want everybody to get the Fu*k down on the ground now! don't you think about doing anything stupid"
Kael "because if you do I will make sure my partners tie ur hand and you'll never see the day of light again"


scene bg bank_night with fade


scene bg roof_top with fade
show kael
Kael "Go, go, go! We got the cash, let’s move!"

show marcus
hide kael
Marcus "I told you bruh this was too risky,"

show leo
hide marcus
Leo "Shut up and run — the cops are right behind us!"


scene bg alley_escape with fade
show kael
Kael "Aight, three of you duck into a dark alley, hearts pounding."

hide kael
show leo
Leo "We lost them… for now."

hide leo
show marcus
Marcus "Where are we even going?"

hide marcus
show kael
Kael "The woods. That cabin from last time."

scene bg woods_dark with dissolve
play sound "audio/heavy_rain.wav" volume 1.0
"Rain begins to fall as the forest closes in around you."

show kael
Kael "We’ll lay low here till morning..."

hide kael
show leo
Leo "This place gives me the creeps."

hide leo
show marcus
Marcus "Why is it so quiet?"

# Flicker effect
scene bg woods_dark
"Suddenly, a cold wind rushes through the trees."

show kael
Kael "What the hell was that?"

"No response was found."

Kael "...Marcus?"

hide kael
show leo
Leo "...?"
Leo "damn this just like the horror movies I use to watch"
hide leo
show kael at left
show leo at right
Kael "Leo, where the hell is Marcus?"
Leo "I don't know how the fu*k should I know"


scene bg dark_bloody_woods with fade
"Blood stains the wet leaves nearby. A dragging trail leads deeper into the trees."

show kael
Kael "Na... no way."

hide kael
show leo
Leo "This can’t be happening…"

# Enter supernatural figure
play sound "whoosh.ogg"
hide leo
show damon at right
show kael at left

damon "You shouldn’t be here."

Kael "Who the hell are you?!"

"The figure’s eyes flash red."

scene black with fade
stop music fadeout 2.0

centered "Untitled Robmpire sequel visual novel coming soon"

return
