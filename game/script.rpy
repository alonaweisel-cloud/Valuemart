# =====================================================================
#  VALUEMART  -  Ren'Py script
#  The player never picks an ending. Every choice quietly feeds a
#  hidden score, and the register totals them at the end.
#
#  HIDDEN SCORES            -> ENDING
#  rationing  (skipped care) -> 1  Silent Symptoms
#  strain     (swallowed it) -> 2  Cardiac Arrest
#  spent      (paid it all)  -> 3  Non-Essential
#  defiance   (fought back)  -> 4  Shelf Life
#  compliance (paid quietly) -> 5  Compound Interest
#
#  `cruelty` rises every scene and controls how the Narrator talks.
#  `persistent` data lets the Narrator remember earlier playthroughs.
# =====================================================================

define n = Character("Narrator", color="#b0b0b0")
define m = Character("Maya", color="#ff9ecb")
define c = Character("The Clerk", color="#ffd23f")
define b = Character("Boss", color="#8fb0ff")

default rationing = 0
default strain = 0
default spent = 0
default defiance = 0
default compliance = 0
default cruelty = 0
default last_tag = ""
default razor_choice = ""
default boss_choice = ""
default persistent.endings_seen = set()
default persistent.last_ending = ""


label start:

    # ---------------------------------------------------------------
    # SCENE 01: PROLOGUE   (cruelty 0: warm guide)
    # ---------------------------------------------------------------
    $ cruelty = 0

    if persistent.last_ending != "":
        n "Oh. You're back. Last time, it was {i}[persistent.last_ending]{/i}."
        n "Don't worry. I'm sure you'll do something different. Probably."

    n "11:55 PM. Your rent auto-drafts at midnight. You have exactly $25.00 in checking and five boring items on your list."
    m "Five minutes. Grab, pay, go. If my balance drops a cent, my rent bounces."
    c "Welcome to ValueMart, Maya! Open twenty-four hours, because inequality never sleeps!"
    m "...How do you know my name?"
    c "We keep a running tab on every woman who walks through those doors! Visit all five departments and the register will calculate your final fate!"
    n "The automatic doors click shut and lock. Oh, that's... {i}(a small, pleased breath){/i} ...not great."
    m "Did you just...?"
    n "Did I what? I said it's not great. Not great at all. For you."
    n "Let's get shopping."


    # ---------------------------------------------------------------
    # SCENE 02: THE RAZOR AISLE   (cruelty 1: amused)
    # ---------------------------------------------------------------
    $ cruelty = 1

    n "A blue four-pack of razors: $5.99. Right beside it, the exact same razor in pink, labeled 'Silky Goddess': $9.99."
    m "Same handle. Same blades. Same mold. Four dollars extra for dye?"
    c "The pink one is for her. The blue one is for him. The price tag is for you."
    m "That's not marketing. That's a hostage situation."
    c "It's gendered marketing! Pastel packaging and 'for her' branding justify forty percent more for the same razor. Also deodorant, body wash, and kids' toys!"
    c "So, Maya. How will you handle the markup?"

    menu:
        "Pay the $9.99. It's only four dollars.":
            $ compliance += 2
            $ razor_choice = "paid"
            $ last_tag = "compliance"
            m "Four dollars. Whatever. I don't have time to fight this."
            c "Four dollars! Today! Then four more tomorrow! It's a subscription to being a woman!"
            n "Four dollars. That's what you charge yourself for being you. I've written it down."

        "Grab the blue one instead.":
            $ defiance += 1
            $ razor_choice = "blue"
            $ last_tag = "defiance"
            m "Blue. I'm not paying a pink tax."
            c "A bold move! Don't worry, nobody here will judge you for stealing masculinity!"
            n "Smart. Annoyingly smart. Enjoy it while it lasts."

        "Slip the pink one into your coat.":
            $ defiance += 3
            $ razor_choice = "stole"
            $ last_tag = "defiance"
            m "If they're going to rob me, I'll rob them first."
            c "Attention shoppers! We have a thief in Aisle One! Or, as our legal team calls it, a woman balancing the books!"
            n "Ohh. I like her. Just remember, Maya, there are always cameras."


    # ---------------------------------------------------------------
    # SCENE 03: THE PHARMACY COUNTER   (cruelty 2: invested)
    # ---------------------------------------------------------------
    $ cruelty = 2

    m "Next, tampons. At least healthcare basics are exempt from sales tax."
    n "You scan a box. The price checker flashes red: STATE LUXURY TAX APPLIED (+8.875%%)."
    m "Luxury tax?! Bleeding every month is not a luxury!"
    c "Per historical tax policy, it is! Right alongside candy, jewelry, and fur coats!"
    m "Viagra and dandruff shampoo are tax-free medical necessities in half the country!"
    c "Tax codes were written without women in the room, Maya. Your cycle gets a yacht rate."
    n "Fur coats, candy, and menstruation. You're living the high life. What will you do?"

    menu:
        "Buy the full box, tax and all.":
            $ spent += 3
            $ compliance += 1
            $ last_tag = "spent"
            m "It's health. I need it. Just pay it."
            c "Excellent! Tax paid, dignity intact, bank account in critical condition!"
            n "A responsible choice. Responsible people always have the most to lose."

        "Buy a single loose pad. Make it last.":
            $ rationing += 3
            $ last_tag = "rationing"
            m "I'll stretch it. Just until Friday."
            c "Resourceful! Stretching is a time-honored tradition in the pink economy!"
            n "Hm. Stretching. I'm going to remember that. I want you to remember it too."

        "Argue with the price checker. Demand a manager.":
            $ defiance += 2
            $ strain += 1
            $ last_tag = "defiance"
            m "Get me a manager. Now. This tax is absurd."
            c "A manager? Of course! Please fill out Form 7B, in triplicate, between 9 and 5."
            m "It's midnight!"
            c "Then you've missed your window, Maya! How unlucky!"
            n "Delightful. A fighter. Fighters last longer, you know. It just hurts more."


    # ---------------------------------------------------------------
    # SCENE 04: THE BREAKROOM HALLWAY   (cruelty 3: taking sides)
    # ---------------------------------------------------------------
    $ cruelty = 3

    n "Your phone rings. 11:57 PM. Your boss. I'd answer. I'd really like to hear this."
    b "Maya. We're giving the senior lead role to Marcus. He just commands the room better."
    b "Also, I need you covering his unpaid weekend shift tomorrow."
    m "I trained Marcus! I do twice his workload for eighty-two cents on his dollar! My heart has been racing for three months..."
    b "If you can't handle it, I'll find someone who can. See you at seven."
    c "Feel that tightness, Maya? That's chronic financial strain and workplace inequity, keeping your nervous system in fight-or-flight."
    n "Oh, she feels it. Look at her, clutching her ribs like a pearl necklace. Well? Say something."

    menu:
        "\"Fine. I'll cover it.\"":
            $ strain += 3
            $ compliance += 1
            $ boss_choice = "yes"
            $ last_tag = "strain"
            m "...Fine. I'll be there."
            b "Good girl."
            c "And just like that, your weekend belongs to Marcus!"
            n "Obedient. Efficient. Terminal. Lovely."

        "\"I want the promotion in writing.\"":
            $ defiance += 2
            $ strain += 1
            $ boss_choice = "pushed"
            $ last_tag = "defiance"
            m "Put it in writing. The promotion, the reasoning, and the pay difference."
            b "Careful, Maya. Attitudes like that make people hard to keep."
            n "Oooh. A negotiator. Do you hear that? That's your career making a small, scared noise."

        "Hang up without answering.":
            $ defiance += 1
            $ strain += 1
            $ boss_choice = "hung_up"
            $ last_tag = "defiance"
            n "You press the red button. The call dies."
            c "Brave! And so, so unemployed!"
            n "Wonderful. Please keep doing this. I love when they think it's a victory."


    # ---------------------------------------------------------------
    # SCENE 05: THE LOCKED CABINET   (cruelty 4: cruel)
    # ---------------------------------------------------------------
    $ cruelty = 4

    n "Total so far: pink markups, luxury taxes, and a boss who thinks Marcus 'commands the room.' You cannot afford both a full box and groceries. I did the math for you. You're welcome."
    m "If I buy the box, I have zero dollars left for food or transit until Friday."
    c "Welcome to period poverty, Maya! Taxes and markups push people to ration supplies past safe limits, or use unsafe substitutes."
    m "That leads to infections. Toxic shock. People actually die from that."
    n "They do. Gruesomely, actually. {i}(a pause, almost fond){/i} Go on. What are you giving up tonight? I have a pen ready."

    menu:
        "Buy the box. Skip food and the train.":
            $ spent += 3
            $ last_tag = "spent"
            m "Health first. I'll walk. I'll eat later."
            c "Dedicated! Nothing says 'self-care' like a three-mile walk on an empty stomach!"
            n "Three miles in winter. I'm already getting excited."

        "Skip the box. Buy food.":
            $ rationing += 3
            $ last_tag = "rationing"
            m "I'll make it work. People do."
            c "They do! And many of them regret it! But hey, you're saving money!"
            n "Another corner cut. They add up, you know. They always do."

        "Put it all on the ValueMart Rewards Card (29.99%% APR).":
            $ compliance += 3
            $ last_tag = "compliance"
            m "Credit card. I'll pay it off on Friday."
            c "Congratulations! You've been approved for lifelong membership!"
            n "'I'll pay it off Friday.' I want that engraved on your headstone."


    # ---------------------------------------------------------------
    # SCENE 06/07: THE ENDLESS RECEIPT   (cruelty 5: gleeful)
    # ---------------------------------------------------------------
    $ cruelty = 5

    n "The receipt printer wakes up. It prints, and prints, and prints. Every extra dollar since you were a child."
    m "'2004: Pink bike markup. 2016: Women's deodorant surcharge. 2025: Dry cleaning blouse fee...'"
    c "Your lifetime balance! A few dollars per item doesn't look deadly on a Tuesday. Compounded over decades, it's tens of thousands in lost purchasing power."

    if razor_choice == "stole":
        n "And there, near the top: 'Theft of one razor, $9.99.' I put it on a separate line. Just for you."
    elif razor_choice == "paid":
        n "Look at the very first line. Four dollars, willingly paid. You taught the register how you'd behave."

    if boss_choice == "yes":
        n "And Marcus's weekend shift? Also on here. Unpaid labor has such lovely totals."

    n "Thirty years of 'just this once.' I've never seen a receipt so long. I'm {i}so{/i} proud of you."
    m "Tens of thousands of dollars... because I was born a woman."
    n "Step forward, Maya. The register is ready. {i}I{/i} am ready."

    menu:
        "Pay the receipt.":
            $ compliance += 3
            $ last_tag = "compliance"
            m "...Fine. Fine. Just add it up."
            n "Good girl. Thank you for being so easy."

        "Tear it up.":
            $ defiance += 2
            $ last_tag = "defiance"
            m "No. I'm not paying for a lifetime of this!"
            n "Fabulous. I'd hate for you to leave without a fight. Fights are my favorite part."

        "Keep reading. Every line.":
            $ strain += 2
            $ compliance += 1
            $ last_tag = "strain"
            m "I want to see every line. I want to know what it cost."
            n "Of course you do. Take all night. Your heart can keep up. {i}(it can't){/i}"

    jump pick_ending


# =====================================================================
#  THE REGISTER TOTALS YOU
# =====================================================================
label pick_ending:

    python:
        scores = {
            "rationing": rationing,
            "strain": strain,
            "spent": spent,
            "defiance": defiance,
            "compliance": compliance,
        }
        top = max(scores.values())
        winners = [k for k, v in scores.items() if v == top]
        # ties go to whatever the player chose most recently
        key = last_tag if last_tag in winners else winners[0]

    c "And now, Maya, the register totals your choices tonight..."
    n "{i}(softly){/i} I think we both know where this is going."

    if key == "rationing":
        jump ending_1
    elif key == "strain":
        jump ending_2
    elif key == "spent":
        jump ending_3
    elif key == "defiance":
        jump ending_4
    else:
        jump ending_5


# =====================================================================
#  ENDINGS
# =====================================================================
label ending_1:
    n "You walk out with a single loose pad in your coat pocket and $25.00 still safe in your account. Rent cleared at midnight. You thought you won."
    m "Stretch it through the shift. Tomorrow is payday. I can buy a full box tomorrow."
    n "You ignored the ache yesterday. You ignored the dizziness on the subway this morning. When the fever hit an hour ago, you told yourself it was exhaustion."
    c "You saved four dollars and eighty-nine cents, Maya. Aren't you proud?"
    m "Get out... how did you get in here? I need to call... my phone..."
    c "When basic hygiene is priced like a privilege, people ration supplies past safe limits. The infection is silent, rapid, and entirely preventable."
    m "It was just... one box..."
    n "I'd tell you it'll be quick. It won't be. I stayed for all of it."
    n "On the official report, they'll write toxic shock and sepsis. They won't write down the price tag. But I will."
    n "Ending 1 of 5: Silent Symptoms."
    $ persistent.endings_seen.add("silent_symptoms")
    $ persistent.last_ending = "Silent Symptoms"
    jump the_end

label ending_2:
    n "The conveyor belt grinds to a halt. You grip the edge to keep your knees from buckling. A crushing vice tightens around your ribs."
    m "No... I worked sixty hours this week. I did everything right. Why is my heart pounding so loud?"
    c "Because you've been running on cortisol and unpaid overtime for years! Eighty-two cents on the dollar means working twice as hard just to tread water!"
    m "I can't... catch my breath... tell my manager I won't make it in at seven..."
    c "Chronic financial insecurity and workplace inequity drive hypertension, stress-induced illness, and sudden cardiovascular failure."
    n "Shhh. Don't fight it. You're so tired, Maya. Doesn't it feel nice to finally stop?"
    n "You sink onto the linoleum beside Aisle 3. Your pulse flutters once, twice, and stops."
    n "Ending 2 of 5: Cardiac Arrest."
    $ persistent.endings_seen.add("cardiac_arrest")
    $ persistent.last_ending = "Cardiac Arrest"
    jump the_end

label ending_3:
    n "You paid the full price and the 8.875%% luxury tax. Your account reads $0.00. Your transit card is empty. Your grocery bag holds exactly one box of tampons."
    m "Three miles. Just walk fast. Keep moving and you'll warm up."
    c "Careful on the ice, Maya! Remember, according to tax codes written generations ago, you're carrying a non-essential luxury item!"
    m "It's healthcare... why did I have to choose between bleeding and taking the bus home..."
    n "Halfway across the unplowed bridge, the wind steals the last of your warmth. You sit on the curb to rest your legs for one second."
    n "Just one. You were so close, Maya. Eleven blocks from warm. I'd have rooted for you, if I were that kind of narrator."
    n "Ending 3 of 5: Non-Essential."
    $ persistent.endings_seen.add("non_essential")
    $ persistent.last_ending = "Non-Essential"
    jump the_end

label ending_4:
    m "I'm not paying it! It's the same product! You just added pink and marked it up!"
    if razor_choice == "stole":
        c "Oh, Maya. You still don't understand how retail works. Also, that razor in your coat is tagged."
    else:
        c "Oh, Maya. You still don't understand how retail works. We don't sell products. We sell the expectation of femininity, and charge a premium for the packaging!"
    m "What is that noise? Why are the shutters coming down?"
    n "Crystal-clear plastic sheeting drops from the ceiling on all four sides of the lane, sealing to the floor with an airtight hiss. Behind you, a wall of glossy pastel-pink cardboard snaps into place."
    m "Hey! Let me out! There's no air in here!"
    c "Functionally identical to the men's version, yet twice the cost! Congratulations, Maya. You're finally part of the brand."
    n "Stamped across your casing in silver letters: 'FOR HER - LIMITED EDITION.' Struggle all you like. It makes you look more premium."
    n "Ending 4 of 5: Shelf Life."
    $ persistent.endings_seen.add("shelf_life")
    $ persistent.last_ending = "Shelf Life"
    jump the_end

label ending_5:
    m "It won't stop printing... 2030: Women's shampoo surcharge. 2045: Senior care pink markup. 2060... How much is this?!"
    c "Tens of thousands in direct markups, plus hundreds of thousands more in lost investment growth! A few dollars seems harmless, until it compounds across a lifetime."
    m "That was my retirement. That was my safety net. I can never pay this off."
    c "Of course you can't! Step behind the register, Maya. Your shift starts now."
    n "You tie the pink apron around your waist. A young woman in her twenties walks in, checking her bank balance on her phone. You smile politely."
    n "You watch your hair turn silver under the humming lights, and ring up items until old age finally claims you behind the counter."
    n "Welcome to the team, Maya. Shifts are forever. Benefits are exposure."
    n "Ending 5 of 5: Compound Interest."
    $ persistent.endings_seen.add("compound_interest")
    $ persistent.last_ending = "Compound Interest"
    jump the_end


label the_end:
    if len(persistent.endings_seen) >= 5:
        jump ending_6_stub
    n "Play again? I'd love to see what else you're willing to sacrifice."
    return


# =====================================================================
#  STUB: unlocked after all five endings (fourth-wall break, DDLC-style)
#  Expand this into a true ending if you want one.
# =====================================================================
label ending_6_stub:
    n "Five endings. You've watched her die five different ways."
    n "I'm curious. Why do you keep coming back? Was one not enough?"
    n "{i}(a pause){/i} You didn't choose any of them, you know. Every one was already in your hands."
    n "Close the game when you're ready. Or don't. I'll be here either way."
    return
