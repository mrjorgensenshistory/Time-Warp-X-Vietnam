# -*- coding: utf-8 -*-
# Route — Muhammad Ali, Louisville (the heavyweight champion who would not step forward; Feb 17, 1966 to June 28, 1971)
# Sources (all via research/ali.md): the Supreme Court per curiam, Clay v. United States, 403 U.S. 698 (Cornell LII); the April 19,
# 1971 oral-argument transcript (supremecourt.gov), which reads his Form 150, his hearing testimony, the local-board clerk's minutes
# and a Chicago Daily News interview into the record; Time, Feb 25, 1966 ("The Draft: Ali Up") and Feb 27, 1978; the Louisville press
# conference clip as transcribed by PBS Wisconsin (Ken Burns, Muhammad Ali, 2021); Firing Line No. 130 (taped Dec 12, 1968; The
# Federalist excerpts); Robert Lipsyte via Daily Kos (Feb 17, 2016); Gotham Center (McCaffrey, 2021); Eig, Andscape (June 1, 2017)
# on the Cleveland Summit; History.com (Klein); Atlanta History Center; Wikipedia (Clay v. United States; Fight of the Century).
# Every <q>…</q> is a sentence he said on the record or a sentence of the record itself (the clerk, Grauman, the Justice Department,
# the Solicitor General, the per curiam, the Nation of Islam's published program, Board chairman Sherman, Bill Russell); every <em>…</em>
# is his own written word (Form 150 in his hand; the 1967 statement as the papers printed it). Where the memo marks a line WORDING
# UNVERIFIED the slide narrates it instead of quoting it. He is "Muhammad Ali" throughout; a0 notes once that the board and the
# courts wrote "Cassius Clay". The slur line later attributed to him (memo Q6) is never printed; the Nation of Islam's position is given
# in his words and the Nation's published program, without comment. The game takes no side on the war.
#
# DECISIONS (7): a2 Feb 17, 1966, Miami: answer the reporters / let the lawyers speak / say I will serve | a4 Feb 28, 1966: file Form
# 150 as a conscientious objector / ask for a deferment / take the exhibition arrangement | a9 Apr 28, 1967, Houston: stand still /
# step forward / step forward and file from inside | a11 May 1967: plead not guilty / take a plea / leave for Canada | a12 June 4, 1967,
# Cleveland: hold / take Arum's deal | a15 early 1968: speak at colleges for fees / stop speaking | a21 autumn 1970: fight Quarry in
# Atlanta / wait for the Court / fight abroad.
# BOTH-GOOD forks: a2 (he talked; three lawyers were already exploring an appeal and silence was the defensible course — Time) and
# a21 (he fought Quarry; waiting for the Court was defensible — memo D12 "not a fail"). Wrong buttons go to ag1–ag10.
# Cautious-right forks: a11 (go to trial, not Canada) and a4 (the paper claim, not the deal). Gump cuts: ag4 `run` (step forward),
# ag3 and ag8 `shrimp` (the exhibition deal, twice).
#
# <!-- VERIFY --> list (slides hedge these; see research/ali.md section 7):
#  - the exact words of Feb 17, 1966: four variants; a3 gives Lipsyte's version and names him as the witness, and says the papers
#    printed another
#  - the 1967 written statement (Q13): read only in excerpts across five outlets; a8 prints two sentences labeled "as the papers
#    printed it" and no more
#  - the written refusal signed in Houston (Q15a) and Lt. Dunkley's words: a9/a10 narrate, no quote
#  - "I will go to jail first" and the April 27, 1967 lines (Q15): a7 narrates
#  - Judge Ingraham's name, the jury's 21 minutes, the passport surrender: from Wikipedia/History.com, not the FJC record; a13 keeps
#    "the jury is out about twenty minutes" and "I hand in my passport"
#  - Grauman hearing date Aug 23, 1966 and Appeal Board date Jan 10, 1967: one search summary each; a5 says "August" and "January"
#  - the Fifth Circuit date May 6, 1968 and the wiretap remand: a16 says "In May the Fifth Circuit affirms"; the remand is not on a slide
#  - the April 1969 suspension by Elijah Muhammad: one wire snippet; a18 says "the record says"
#  - the Mansfield ruling date (Sept 14, 1970 unconfirmed): a20 says "In September"
#  - the exhibition deal: pressed by his promoters (Eig); the Pentagon denied the Army offered one (Time 1978); ag3/ag4/ag8 say so
#  - the Cleveland Summit's purpose: two versions (support vs. selling the deal); a12 gives both
#  - the Howard University speech wording (Q14): a7 narrates
#  - his words on June 28, 1971 (Q31) and the statement after conviction (Q16): a13 and a26 narrate
#  - the college-tour fees ($1,000–$3,000) and "about 200 colleges": search summaries; a15 says "a thousand dollars and up" and
#    "campus after campus"
# WORDING UNVERIFIED quotes NOT used: "I said I was the greatest, not the smartest"; the 1967 Chicago Tribune "you would not have to
# draft me. I would join"; Q14 Howard lines; Q15 April 27 lines; Q15a; Q16; Q18; Q19 (date unsettled); Q20 Iowa campus talk (AI
# transcript); Q25 on Frazier; Q29; Q30; Q31; Q32.
# PHOTOS: 21 files fetched from Wikimedia Commons into images/ as ali_*.jpg (two LoC World-Telegram & Sun photos, archive-certified
# PD: Rosenberg 1967, Wolfson 1964; one NARA/USMC photo, July 1966; the rest are 1964–71 US press photos tagged PD-US-no notice on
# Commons — Commons users' determinations on no-notice newspaper photos, acceptable for classroom use). The Supreme Court slides use the
# shared images/shared_supreme_court.jpg. The card is a 700×700 crop of the 1967 Rosenberg LoC portrait (cph.3c15435). No PD photo of
# the Cleveland Summit exists (Tomsic/Getty); a12 is narrated over the Rosenberg portrait. Credits in images/CREDITS_ali.md.

ROUTE = dict(
    id="ali", name="Muhammad Ali", short="ALI", color="#6FA3D8", music="price.mp3",
    role="Louisville · the champion who would not step forward", years="1966–1971",
    portrait="card_ali.jpg",
)

S = []
def add(**k): S.append(k)

# ---------------------------------------------------------------- 1964–1966
add(id="a0", type="intro", year="LOUISVILLE, KENTUCKY · MARCH 1964", title="MUHAMMAD ALI", photo="ali_upi_1964.jpg",
    lines=["I am Muhammad Ali. I am 22 years old. I was born in Louisville, Kentucky, on January 17, 1942, and on February 25, 1964, in Miami Beach, I beat Sonny Liston for the heavyweight championship of the world.",
           "The next morning I tell the reporters I am a member of the Nation of Islam. On March 6 Elijah Muhammad gives me my name. My draft board, Louisville Local Board No. 47, and every court in this story will keep writing the name I was born with: Cassius Clay. That is their paper. I am Muhammad Ali.",
           "This winter the Army gave me its mental test twice. I failed it twice. The Selective Service System classes me 1-Y: fit to serve only in a national emergency.",
           "I am the champion of the world and the Army does not want me. That is about to change."],
    terms=[("1-Y", "a draft class for men who failed the Army's tests; called only in a national emergency")],
    buttons=[dict(text="Begin", target="a1")])

add(id="a1", type="story", year="FEBRUARY 17, 1966", title="1-A", photo="ali_vietnam_1966_nara.jpg", sfx="pen", tick="1966-ali-1a",
    lines=["In November 1965 the Army lowers the passing score on its mental test. The war needs men. Men classed 1-Y in 1964, me among them, are acceptable now without taking the test again.",
           "February 3, 1966: a statement of acceptability comes in the mail. February 14: I write my board and ask for a lower class, including that of conscientious objector. February 17: the board meets in Louisville and reclassifies me 1-A. Available for service.",
           "The board chairman, J. Allen Sherman, tells the press: <q>Clay's 24 years old and single, so that puts him right up there.</q>",
           "I am in Miami, training to fight Ernie Terrell in Chicago on March 29. I find out from the reporters."],
    terms=[("1-A", "available for military service; the class the draft called from"), ("RECLASSIFICATION", "a draft board changing a man's class, here from 1-Y to 1-A")],
    log="Feb 17, 1966 — Reclassified 1-A. The Army lowered its test score and I passed without taking it.",
    buttons=[dict(text="Continue", target="a2")])

add(id="a2", type="decision", year="MIAMI · FEBRUARY 17, 1966", title="THE PHONE WILL NOT STOP", photo="ali_ap_1965.jpg",
    lines=["The rented bungalow in Miami. The phone has rung all afternoon. Robert Lipsyte of the New York Times is on the porch with a notebook. Television trucks are on the street.",
           "Three lawyers are already looking at an appeal. Nothing I say today changes the board's paper. Anything I say today goes in every paper in the country.",
           "Last year I paid about $338,000 in federal tax on $451,000 of fight earnings. The Army pays a private about $80 a month. The question is whether I say that out loud."],
    buttons=[dict(text="Go out on the porch and answer every reporter who asks.", target="a3", good=True,
                  log="Feb 17, 1966 — I went out on the porch and talked. Every paper printed it."),
             dict(text="Say nothing today. Let the three lawyers speak for me first.", target="a3", good=True,
                  log="Feb 17, 1966 — I let the lawyers speak first. The papers found my words soon enough."),
             dict(text="Tell them I will serve if called, and let the lawyers quietly sort it out.", target="ag1")])

add(id="ag1", type="gameover", cut="paper", back="a2", photo="ali_ap_1965.jpg",
    lines=["I tell the porch I will go if they call me. It is on the wire by dinner.",
           "A conscientious objector has to show the government his objection is sincere and consistent. A champion who said on February 17 that he would serve has just handed the Justice Department its best exhibit."],
    fact="What really happened: he never said he would serve. The Justice Department's 1966 letter argued anyway that <q>his conscientious objector claim was not asserted until military service became imminent.</q> He had written his board claiming conscientious objection on February 14, before the reclassification.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="a3", type="story", year="MIAMI · FEBRUARY 17–25, 1966", title="WHY ME?", photo="ali_ap_1965.jpg",
    lines=["Lipsyte writes down what I say on the porch. <q>Why are they so anxious to pay me $80 a month—me, who in two fights pay for six new jet planes.</q> <q>I can't understand why they picked me without testing me to see if I'm wiser or worser.</q>",
           "<q>I'm fighting for the Government every day.</q> I tell Time magazine it has occurred to me that I might be a conscientious objector.",
           "Then the sentence. Lipsyte, who was on the porch, recalls it as <q>I ain't got nothing against them Vietcong.</q> The papers print it with other words. Nobody recorded it. A sharper line about the Viet Cong will be put in my mouth years from now; I did not say it in 1966.",
           "Within a week Illinois will not license the Terrell fight. On March 29 I fight George Chuvalo in Toronto instead."],
    terms=[("VIET CONG", "the communist guerrilla force fighting the South Vietnamese government and the United States")],
    log="Feb 1966 — 'Why me?' The Viet Cong line, as Lipsyte recalled it. Chicago threw the fight out; Toronto took it.",
    buttons=[dict(text="Continue", target="a4")])

add(id="a4", type="decision", year="FEBRUARY 28, 1966", title="FORM 150", photo="ali_elijah_1964.jpg",
    lines=["The board mails me Special Form 150, the application for conscientious-objector status. I fill it in by hand. <em>Muslim means 'Peace', total submission to the will of the law, do not take the lives of anyone.</em>",
           "The Nation of Islam's published program says it plainly: <q>We do not believe this nation should force us to take part in such wars for we have nothing to gain from it unless it agrees to give us the necessary territory wherein we may have something to fight for.</q> Elijah Muhammad himself served about four years in prison in the 1940s for refusing to register.",
           "There are other doors. Men with the right job or the right family claim deferments. In the last war Joe Louis went in and boxed exhibitions for the troops; people around me say the same arrangement could be had. I am not a student; a 2-S is not open to me."],
    terms=[("CONSCIENTIOUS OBJECTOR", "a man who refuses to fight in any war because of religious training and belief; the law let him claim exemption"), ("DEFERMENT", "a delay of the draft for school, a job, or a family hardship")],
    buttons=[dict(text="File Form 150. Claim conscientious objection on my religion, in my own hand.", target="a5", good=True,
                  log="Feb 28, 1966 — I returned Form 150 in my own handwriting: Muslim means peace."),
             dict(text="Ask the board for a hardship or occupational deferment instead. Keep religion out of it.", target="ag2"),
             dict(text="Take the Joe Louis route: go in, box exhibitions for the troops, keep the title.", target="ag3")])

add(id="ag2", type="gameover", cut="blank", back="a4", photo="ali_elijah_1964.jpg",
    lines=["I ask for a deferment. The board reads my file: single, no dependents, no job the country cannot do without. The deferment is denied in minutes.",
           "I have put nothing in the file about what I believe. When the call comes there is no claim to appeal."],
    fact="What really happened: he returned Form 150 on February 28, 1966, claiming conscientious-objector status on the ground of his religion. Every court that heard the case for the next five years was arguing about that form. No deferment was open to him.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="ag3", type="gameover", cut="shrimp", back="a4", photo="ali_elijah_1964.jpg",
    lines=["I take the arrangement. A uniform, exhibitions on the bases, the title kept warm. The Pentagon says no such deal was ever offered; my promoters say it was theirs to arrange.",
           "The claim I filed said I could not take part in war in any form. A soldier under orders, in any uniform, has just answered that question for me."],
    fact="What really happened: he refused it, and said in December 1968 why the refusal was the proof: <q>If I was not sincere, then I would have easily went to Vietnam, boxin' exhibitions, and made a couple of cool million.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="a5", type="story", year="LOUISVILLE · AUGUST 1966 – JANUARY 1967", title="THE HEARING", photo="ali_muhammad_speaks_1965.jpg", tick="1966-draft-calls",
    lines=["Draft calls pass 30,000 a month this year. My local board and the Kentucky Appeal Board turn me down; the law sends the claim to the Justice Department. The FBI builds a file about six inches thick. In March the board clerk had written in the minutes: <q>Clay objects to being in service because he has no quarrel with the Viet Cong.</q>",
           "In August I sit before a retired Kentucky judge, Lawrence Grauman, with the Qur'an and a copy of Muhammad Speaks on the table. He asks what I rely on. <q>I think you could find them in the Holy Koran and this book that you've got here, Message to the Black Man, written by the Honorable Elijah Muhammad.</q>",
           "<q>But the Holy Koran do teach us that we do not take part of, in any part of war unless declared by Allah Himself or unless it's an Islamic world war or a holy war.</q>",
           "Grauman writes: <q>The Registrant was sincere in his objections on a religious ground to participate in war in any form.</q> He recommends my claim. In November the Justice Department tells the Appeal Board the opposite: that my objection is <q>primarily political and racial</q> and was not raised until service was near. In January the Appeal Board denies me, 1-A, without giving a reason."],
    terms=[("APPEAL BOARD", "the state board that reviewed a local draft board's decision; its paper went to the Justice Department")],
    log="Aug 1966 – Jan 1967 — Judge Grauman found me sincere. The Justice Department said otherwise. The Appeal Board said no and gave no reason.",
    buttons=[dict(text="Continue", target="a6")])

# ---------------------------------------------------------------- 1967
add(id="a6", type="story", year="NEW YORK AND LOUISVILLE · MARCH 1967", title="THE LAST FIGHT", photo="ali_folley_1967.jpg", sfx="camera",
    lines=["February 20, 1967: the board denies my claim to be classed a Muslim minister, 4-D, four votes to nothing. More than 100,000 men hold that exemption. I have moved my legal residence to Houston, Local Board No. 61.",
           "March 22, Madison Square Garden. I knock out Zora Folley. I do not know it is my last fight for three and a half years.",
           "March 29, Louisville. Dr. Martin Luther King is in my home town for the open-housing marches. I speak at Antioch Baptist Church. The city I grew up in still decides by law where a Black family may buy a house."],
    log="Mar 1967 — Folley in seven at the Garden. Dr. King in Louisville for open housing.",
    buttons=[dict(text="Continue", target="a7")])

add(id="a7", type="story", year="LOUISVILLE · LATE MARCH – APRIL 27, 1967", title="TEN THOUSAND MILES", photo="ali_louisville_antioch_1967.jpg",
    lines=["The induction order is set for April 28 in Houston. In Louisville I face the cameras. <q>Why should me and other so-called Negroes go 10,000 miles away from home here in America to drop bombs and bullets on other innocent brown people who's never bothered us? And I will say directly, no, I will not go 10,000 miles to help kill innocent people.</q>",
           "April 22, Washington. I speak to about a thousand students on the steps of Douglass Hall at Howard University. A student offers to take my place in the Army. The Post reports that I tell him no.",
           "April 27, Houston. A federal judge refuses to stop the induction. I tell the reporters I am ready to go to jail. The morning paper prints it."],
    terms=[("INDUCTION", "the ceremony where a drafted man steps forward and becomes a soldier")],
    log="Spring 1967 — 'I will not go 10,000 miles to help kill innocent people.' Howard. The judge in Houston says no.",
    buttons=[dict(text="Continue", target="a8")])

add(id="a8", type="story", year="HOUSTON · APRIL 28, 1967 · 8:30 A.M.", title="701 SAN JACINTO STREET", photo="ali_houston_arrival_1967.jpg",
    lines=["The Armed Forces Examining and Entrance Station, 701 San Jacinto Street. I wave to the people on the sidewalk and go in with the other draftees. The others are going to Fort Polk, Louisiana, tonight.",
           "I have a typed statement for the reporters. As the papers print it: <em>Why should they ask me to put on a uniform and go 10,000 miles from home and drop bombs and bullets on brown people in Vietnam while so-called Negro people in Louisville are treated like dogs and denied simple human rights?</em> <em>I have nothing to lose by standing up for my beliefs.</em>",
           "Inside there is a physical, forms, a long wait, and a room where a lieutenant will read names."],
    log="Apr 28, 1967 — Houston. I hand the reporters my statement and go in.",
    buttons=[dict(text="Continue", target="a9")])

add(id="a9", type="decision", year="HOUSTON · APRIL 28, 1967", title="ONE STEP FORWARD", photo="ali_houston_arrival_1967.jpg", tick="1967-ali-houston",
    lines=["The induction room. Lieutenant Steven Dunkley reads the names. A man steps forward when he hears his, and when he does he is in the Army.",
           "He reads the name on my papers. Cassius Clay. I do not move. He reads it again. An officer takes me aside and tells me what the law says: refusing is a felony, five years in prison and a ten-thousand-dollar fine. Then they read it a third time.",
           "Joe Louis stepped forward in 1942 and boxed for the troops. People around me say the Army would do the same for me; the Pentagon will say it never offered. If I step forward I keep the title. If I stand still I lose it today."],
    buttons=[dict(text="Stand still. Three times. Then sign the paper that says I refuse.", target="a10", good=True,
                  log="Apr 28, 1967 — They called the name three times. I stood still and signed the refusal."),
             dict(text="Step forward. Serve two years, most likely in Special Services, boxing for the troops.", target="ag4"),
             dict(text="Step forward now, then file for discharge as a conscientious objector from inside the Army.", target="ag5")])

add(id="ag4", type="gameover", cut="run", back="a9", photo="ali_houston_arrival_1967.jpg",
    lines=["I step forward. I am Private Clay of the United States Army, and I go wherever the Army sends me. The Army, not my promoters, decides whether that is a boxing ring.",
           "Yesterday I told the reporters I would be a hypocrite if I did this. Every paper in the country has the sentence."],
    fact="What really happened: he did not step forward when the name was called three times, and signed a written refusal. The Pentagon denied that any Special Services arrangement was ever offered him. An inducted soldier served under orders; a Joe Louis arrangement was a hope, not a contract.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="ag5", type="gameover", cut="clock", back="a9", photo="ali_houston_arrival_1967.jpg",
    lines=["I step forward and plan to file from inside. The Army's own rules let a soldier apply for discharge as a conscientious objector, and the Army decides that application in its own time, in uniform, under its orders.",
           "My claim said I could not take part in war in any form. I took part the moment I stepped."],
    fact="What really happened: he stood still. The conscientious-objector claim he had filed in 1966 was a civilian claim, decided by draft boards, the Justice Department and the federal courts. Stepping forward would have ended that case and started a different one inside the Army.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="a10", type="story", year="APRIL 28 – MAY 8, 1967", title="THE SAME AFTERNOON", photo="ali_covington_1967.jpg", sfx="camera",
    lines=["I sign a written refusal: I claim exemption as a minister of the religion of Islam. Lieutenant Colonel McKee, the station commandant, walks me out.",
           "Before the day is over the New York State Athletic Commission suspends my license and the World Boxing Association takes away my title. Other commissions follow. I have not been charged with anything yet.",
           "May 8, 1967. A federal grand jury in Houston indicts me for refusing induction. My lawyer is Hayden Covington. The United States Attorney, Morton Susman, has already said I will stay free to fight and preach while the case goes on."],
    terms=[("INDICTMENT", "a grand jury's formal charge that sends a case to trial")],
    log="Apr 28 – May 8, 1967 — License suspended and title taken the same day. Indicted May 8.",
    buttons=[dict(text="Continue", target="a11")])

add(id="a11", type="decision", year="HOUSTON · MAY 1967", title="THE PLEA", photo="ali_houston_baby_1967.jpg",
    lines=["Every indicted man faces the same choice at arraignment. Plead guilty and take the sentence. Plead not guilty and go to trial before a Houston jury, with the maximum sentence on the table if I lose.",
           "Covington says the case is not the jury's; it is the appeal's. The draft boards' paper has holes in it. Only a trial, a verdict and an appeal can get that paper in front of a higher court.",
           "I still hold my passport. Men my age are crossing into Canada every week. There is also a fight to be had in London or Frankfurt for a man who can get there."],
    buttons=[dict(text="Plead not guilty. Go to trial, take the verdict, and appeal it.", target="a12", good=True,
                  log="May 1967 — I pleaded not guilty. The case would be won or lost on appeal."),
             dict(text="Plead guilty. Ask for a light sentence and get the whole thing behind me.", target="ag6"),
             dict(text="Use the passport while I still have it. Fight abroad and let the lawyers argue from a distance.", target="ag7")])

add(id="ag6", type="gameover", cut="gavel", back="a11", photo="ali_houston_baby_1967.jpg",
    lines=["I plead guilty. There is nothing for a jury to decide and nothing for a higher court to review.",
           "The sentence is the judge's to set. The Appeal Board's missing reasons, the Justice Department's letter, the eight justices in 1971: none of it is ever read, because there is no appeal."],
    fact="What really happened: he pleaded not guilty and was tried June 19–20, 1967. The conviction was appealed for four years and reversed by the Supreme Court on June 28, 1971. A guilty plea would have waived that appeal. No record shows him a specific plea offer; this was the choice every indicted man had.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="ag7", type="gameover", cut="panic", back="a11", photo="ali_houston_baby_1967.jpg",
    lines=["I take a fight abroad and do not come back for the trial date. The bond is forfeited and a warrant is issued. The appeal that will one day free me is never filed, because a man who runs has no appeal.",
           "I am the heavyweight champion of nowhere."],
    fact="What really happened: he stayed. On Firing Line in December 1968 he said <q>I'm not leavin' the country, but this is legal, what I'm doin' is legal.</q> His passport was surrendered at sentencing in June 1967 and he did not leave the United States until the case was over.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="a12", type="decision", year="CLEVELAND · JUNE 4, 1967", title="THE SUMMIT", photo="ali_rosenberg_1967.jpg",
    lines=["10511 Euclid Avenue, Cleveland. Jim Brown has called the meeting. Around the table: Brown, Bill Russell, Lew Alcindor, Willie Davis, Curtis McClinton and others. There is a photograph of this room; it is not free to show, so you will have to picture the table.",
           "The promoter Bob Arum has a deal one of his law partners worked out: I box exhibitions for the troops in uniform and the charge goes away. Arum's company, Main Bout, has partners in this room and in the Nation of Islam, and they all make money if I fight. The writer Jonathan Eig says the meeting was called to sell me that deal. Some of the men there say they only came to help.",
           "The questions go on for hours. The men asking are my friends. The Pentagon will say no such deal was ever on its table."],
    buttons=[dict(text="Hold. Tell them what I told the draft board, and let them decide what to say to the press.", target="a13", good=True,
                  log="June 4, 1967 — Cleveland. My friends questioned me for hours. I held. They backed me."),
             dict(text="Take the deal my own side brought me: exhibitions in uniform, charge dropped, title back.", target="ag8")])

add(id="ag8", type="gameover", cut="shrimp", back="a12", photo="ali_rosenberg_1967.jpg",
    lines=["I take the deal my friends brought. It is a good deal for Main Bout and a good deal for the Army.",
           "It is the second time the exhibition arrangement has been put in front of me and the second time I would have to answer the same question: a man who cannot take part in war in any form, in a uniform, under orders."],
    fact="What really happened: he held, and the athletes announced their support at a press conference. He told it: <q>There's nothing new to say.</q> Bill Russell said that month: <q>I'm not worried about Muhammad Ali. He is better equipped than anyone I know to withstand the trials in store for him. What I'm worried about is the rest of us.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="a13", type="story", year="HOUSTON · JUNE 19–20, 1967", title="TWENTY MINUTES", photo="ali_leaving_court_1967.jpg", sfx="pen", tick="1967-ali-convicted",
    lines=["United States District Court, Houston. The jury is six men and six women, all white. The government has to prove one thing: that I was called and did not step. It takes two days. I do not testify.",
           "The jury is out about twenty minutes. Guilty. The judge gives the maximum: five years in prison and a $10,000 fine. I hand in my passport. I am free on bond while the appeal goes up.",
           "I put out a statement. The papers say I have two choices, jail or the Army. I say there is a third one, and it is justice.",
           "I am 25 years old. I cannot box in the United States and I cannot leave it."],
    terms=[("BOND", "money or a promise that lets a convicted man stay free while his appeal is heard")],
    log="June 20, 1967 — Guilty in about twenty minutes. Five years, $10,000. Passport gone. Free on bond.",
    buttons=[dict(text="Continue", target="a14")])

add(id="a14", type="story", year="CHICAGO AND WASHINGTON · OCTOBER 1967", title="THE APPEAL", photo="ali_eskridge_1967.jpg", tick="1967-march-pentagon",
    lines=["October 16, Houston. I have a new lawyer: Chauncey Eskridge of Chicago. The appeal goes to the Fifth Circuit in New Orleans. It will be years.",
           "October 21. In Washington tens of thousands march on the Pentagon against the war. I am not there. My case is my protest, and it is in a filing cabinet in New Orleans.",
           "I have no license, no passport and no income."],
    log="Oct 1967 — Eskridge takes the appeal. A hundred thousand march on the Pentagon.",
    buttons=[dict(text="Continue", target="a15")])

# ---------------------------------------------------------------- exile, 1968–1970
add(id="a15", type="decision", year="CHICAGO · JANUARY–FEBRUARY 1968", title="THE COLLEGE TOUR", photo="ali_chicago_rally_1967.jpg", tick="1968-tet",
    lines=["January 30, 1968. The Tet Offensive: the Viet Cong and the North Vietnamese attack cities and towns across South Vietnam at once, including Saigon. The country that was told the war was being won is watching it on television.",
           "I am in Chicago with no license, no passport, and bills. Temple University offers me a thousand dollars to come and speak. Other colleges will pay more, with dinner and a hotel room. Students want to hear me on the war, on my religion, on the draft.",
           "Eskridge knows what the Justice Department did with my hearing words. Everything I say on a campus can be read back to a judge as proof my objection is political, not religious."],
    buttons=[dict(text="Take the dates. Speak on campus after campus for a thousand dollars and up.", target="a16", good=True,
                  log="1968 — I took the college dates. A thousand dollars and up, campus after campus."),
             dict(text="Turn the colleges down. Say nothing in public until the appeal is decided.", target="ag9")])

add(id="ag9", type="gameover", cut="broke", back="a15", photo="ali_chicago_rally_1967.jpg",
    lines=["I turn the colleges down and wait for the courts in silence. The courts take four years.",
           "No ring, no passport, no stage. By the second year the debts are the only thing growing."],
    fact="What really happened: he spoke on campuses across the country in 1968 and 1969 for fees of roughly a thousand dollars and up. In December 1968 he said: <q>I'm in about 485-thousand dollars worth of debt, now, which the courts say I don't have to pay until I can earn it.</q> The Supreme Court never reached what he said on campus; it decided the case on the draft boards' paper.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="a16", type="story", year="CHICAGO · FEBRUARY–MAY 1968", title="WHAT I TELL THEM", photo="ali_noi_convention_1968.jpg", tick="1968-lbj",
    lines=["February 25, the Nation of Islam's annual convention in Chicago. I speak and Elijah Muhammad listens. On the campuses I say what I told the Chicago Daily News: <q>Those Viet Cong are not attacking me; these Viet Cong are riding a very nasty war over there. There is a lot of people getting killed. Why should we Muslims get involved?</q>",
           "March 31. President Johnson goes on television and says he will not run for another term.",
           "In May the Fifth Circuit affirms my conviction. The judges write that the draft boards had decided against my <q>basic sincerity</q>. Five years still stands. Eskridge asks the Supreme Court to hear the case.",
           "To Howard Cosell, on television: <q>I have a belt at home that says world heavyweight champion. And for a man to be the champion he's gonna have to take my belt.</q>"],
    log="Spring 1968 — The campuses. Johnson will not run. The Fifth Circuit says five years stands.",
    buttons=[dict(text="Continue", target="a17")])

add(id="a17", type="story", year="CHICAGO · AUGUST 28 AND DECEMBER 12, 1968", title="FIRING LINE", photo="ali_reading_1968.jpg", tick="1968-chicago",
    lines=["August 28. The Democratic convention is in my city. On Michigan Avenue the police club demonstrators in front of the cameras while the delegates vote inside. I watch it on television in my living room like everybody else.",
           "December 12. William F. Buckley's program, Firing Line, taped in New York. He asks whether I will leave the country. <q>I'm not cryin', I'm not hijackin' no planes, I have my draft card, it's not burnt.</q> <q>I'm not leavin' the country, but this is legal, what I'm doin' is legal.</q>",
           "He asks about Elijah Muhammad. <q>No, I follow him, I can't be different from him. I follow him.</q> <q>Everything I got comes from him. He taught me who I was, he made me proud, he made me fearless.</q>",
           "He asks whether I miss boxing. <q>No, I miss the money, not boxing.</q>"],
    log="Dec 1968 — Firing Line. 'I have my draft card, it's not burnt.' $485,000 in debt.",
    buttons=[dict(text="Continue", target="a18")])

add(id="a18", type="story", year="1969", title="SUSPENDED", photo="ali_noi_convention_1968.jpg", tick="1969-moratorium",
    lines=["April 1969. On television I say I want to box again, for the money. The record says Elijah Muhammad answers in Muhammad Speaks: I am suspended from the Nation of Islam for a year and the name he gave me is withdrawn. I am barred from the ring by the state and from my own mosque by my teacher. I still call myself Muhammad Ali.",
           "October 13. I am a guest on the Joe Namath Show. October 15, the Moratorium: millions of people across the country stop work and school for a day against the war. I am a man who turns up on talk shows now.",
           "December. I act in a Broadway musical, Buck White. It closes in a week."],
    terms=[("MORATORIUM", "Oct 15, 1969: a nationwide day of protest against the war, in cities and on campuses")],
    log="1969 — Suspended by Elijah Muhammad for saying I want to box for money. The Moratorium. Broadway for a week.",
    buttons=[dict(text="Continue", target="a19")])

add(id="a19", type="story", year="DECEMBER 1969 – JANUARY 1970", title="THE COMPUTER FIGHT", photo="ali_rosenberg_1967.jpg", tick="1969-lottery",
    lines=["December 1, 1969. The first draft lottery. Men born from 1944 to 1950 watch capsules with their birthdays drawn from a drum on television. I was born in 1942; this is not for me. It is for the students I spoke to.",
           "January 1970. A radio man named Murray Woroner has fed a computer my record and Rocky Marciano's and filmed us acting out its verdict. It plays in more than a thousand theaters. The computer picks Marciano. I sued Woroner for a million dollars and settled for ten thousand by agreeing to do it.",
           "<q>The people would like to see me fight, but the boxing officials and the politicians haven't got the guts.</q>"],
    terms=[("DRAFT LOTTERY", "Dec 1, 1969: birthdates drawn at random set the order men were called")],
    log="Dec 1969 — The lottery; not for me. Jan 1970 — A computer says Marciano beats me.",
    buttons=[dict(text="Continue", target="a20")])

add(id="a20", type="story", year="MAY – SEPTEMBER 1970", title="ATLANTA OPENS A DOOR", photo="ali_atlanta_1970.jpg", tick="1970-kent",
    lines=["May 4, 1970. National Guardsmen fire on students at Kent State University in Ohio. Four are killed. Campuses across the country shut down. On the Dick Cavett Show I say <q>The system is built on war.</q>",
           "August. Georgia has no state boxing commission. A state senator, Leroy Johnson, works it out with Mayor Sam Massell, and the City of Atlanta licenses me to fight. Governor Lester Maddox cannot stop it; he calls the fight date a day of mourning.",
           "In September a federal judge in New York, Walter Mansfield, rules that the New York commission licensed dozens of men with criminal records while refusing me, and that the refusal was arbitrary. My conviction still stands. The Supreme Court has not said whether it will hear me."],
    log="May 1970 — Kent State. Aug 1970 — Atlanta licenses me. Sept 1970 — A judge orders New York to.",
    buttons=[dict(text="Continue", target="a21")])

add(id="a21", type="decision", year="ATLANTA · SEPTEMBER 1970", title="FIGHT NOW, OR WAIT", photo="ali_atlanta_1970.jpg",
    lines=["Jerry Quarry will fight me in Atlanta on October 26. I have not fought in three and a half years. I am 28.",
           "If I lose, the papers will say the exile beat me and the five years are still there. If the Supreme Court takes the case and rules against me, I go to prison whether I have fought or not.",
           "Waiting is a choice too. More exhibitions, more campuses, a body a year older. Promoters abroad are calling again, but my passport is in a government drawer."],
    buttons=[dict(text="Take the Atlanta license. Fight Quarry on October 26 with the conviction still standing.", target="a22", good=True,
                  log="Oct 1970 — I took the Atlanta license and fought Quarry with the conviction still standing."),
             dict(text="Wait for the Court. Keep the exhibitions and the campuses going until the case is decided.", target="a22", good=True,
                  log="1970 — I waited on the Court and kept working. The license was still there when I was ready."),
             dict(text="Take a real purse abroad. London or Frankfurt will license me tomorrow.", target="ag10")])

add(id="ag10", type="gameover", cut="dust", back="a21", photo="ali_atlanta_1970.jpg",
    lines=["I take the foreign purse. I have no passport; it was surrendered at sentencing. Leaving the country while on bond is a violation of the bond.",
           "The fight never happens and the appeal that is eight months from the Supreme Court is forfeited at the border."],
    fact="What really happened: he fought in Atlanta on October 26, 1970, and did not leave the country until the case was over. His passport had been in the government's hands since June 1967. He had said on Firing Line that leaving was the one thing he would not do.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="a22", type="story", year="ATLANTA · OCTOBER 26, 1970", title="FORTY-THREE MONTHS", photo="ali_belt_1971.jpg", sfx="whistle", tick="1970-ali-returns",
    lines=["Atlanta Municipal Auditorium. About five thousand people, most of them Black. My first fight in forty-three months.",
           "Quarry is cut over the left eye in the third round and the referee stops it. I am a boxer again. I am still a convicted man.",
           "December 7, Madison Square Garden, with the New York license the judge ordered: I stop Oscar Bonavena in the fifteenth. In January 1971 the Supreme Court agrees to hear my case, on one narrow question: whether its 1970 ruling in Welsh applies to me. Justice Marshall, who was Solicitor General when my prosecution began, will not take part."],
    terms=[("CERTIORARI", "the Supreme Court's agreement to hear a case; it takes only a few of the thousands asked")],
    log="Oct 26, 1970 — Quarry stopped in three. Dec 1970 — Bonavena. Jan 1971 — The Court will hear me.",
    buttons=[dict(text="Continue", target="a23")])

# ---------------------------------------------------------------- 1971
add(id="a23", type="story", year="MADISON SQUARE GARDEN · MARCH 8, 1971", title="THE FIGHT OF THE CENTURY", photo="ali_frazier_training_1971.jpg",
    lines=["Joe Frazier holds the title they took from me. Each of us is guaranteed $2.5 million. 20,455 people in the Garden; about 300 million watching around the world. My draft conviction is still standing tonight.",
           "Fifteen rounds. In the fifteenth his left hook puts me on the floor and I am up at four. The judges give it to Frazier, unanimously. It is the first time I have lost as a professional.",
           "The next day I tell the press that what matters is how you lose. Six weeks from now Eskridge stands up in the Supreme Court."],
    log="Mar 8, 1971 — Frazier, by decision, after the knockdown in the fifteenth. My first loss. The conviction still stands.",
    buttons=[dict(text="Continue", target="a24")])

add(id="a24", type="story", year="THE SUPREME COURT · APRIL 19, 1971", title="ORAL ARGUMENT", photo="shared_supreme_court.jpg",
    lines=["Chauncey Eskridge argues for me. Solicitor General Erwin Griswold argues for the United States. A justice asks him whether the government questions the sincerity of my claim. <q>No, Mr. Justice, we do not.</q> Whether it questions that the claim is religiously rooted. <q>Certainly not, Mr. Justice.</q>",
           "Griswold argues only the third point: that my objection is to this war, not to war in any form, and he reads my hearing words about a holy war to prove it.",
           "What happens next in the justices' conference is told only as two Washington Post reporters later reconstructed it from clerks: a 5-3 vote to affirm, Justice Harlan assigned the opinion, Harlan's clerks handing him Message to the Blackman in America, Harlan switching, a 4-4 tie that would have sent me to prison with no opinion at all, and Justice Stewart proposing a narrower ground everyone could sign. The record shows only what came out."],
    terms=[("SOLICITOR GENERAL", "the lawyer who argues the United States government's cases in the Supreme Court")],
    log="Apr 19, 1971 — The government concedes my sincerity and my religion in open court, and argues the third point.",
    buttons=[dict(text="Continue", target="a25")])

add(id="a25", type="story", year="JUNE 13, 1971", title="THE WAIT", photo="shared_supreme_court.jpg", tick="1971-pentagon-papers",
    lines=["June 13, 1971. The New York Times begins printing the Pentagon Papers, the Defense Department's own secret history of the war, showing that what the government told the country about Vietnam and what it knew were two different things.",
           "I am training in Chicago for a fight with Jimmy Ellis in July. The Court's term ends this month. My case is one of the last undecided.",
           "If they affirm, I go to prison for five years. If they reverse, I walk. I have been waiting four years and two months."],
    terms=[("PENTAGON PAPERS", "the Defense Department's secret study of the war, leaked to the press in June 1971")],
    log="June 13, 1971 — The Pentagon Papers. My case is one of the last of the term.",
    buttons=[dict(text="Continue", target="a26")])

add(id="a26", type="story", year="CHICAGO · JUNE 28, 1971", title="EIGHT TO NOTHING", photo="ali_upi_1971.jpg", sfx="pen", tick="1971-clay",
    lines=["A corner store on the South Side of Chicago. I am walking out when the shopkeeper runs after me. The Supreme Court has reversed my conviction, 8-0.",
           "The Court does not decide whether a member of the Nation of Islam is a conscientious objector. It decides that the Appeal Board gave no reasons; that the government now admits two of the three grounds in its 1966 letter were wrong; that there is <q>absolutely no way of knowing upon which of the three grounds offered in the Department's letter it relied</q>; and that <q>the integrity of the Selective Service System demands, at least, that the Government not recommend illegal grounds.</q>",
           "A reporter asks whether I will sue for the lost years. I say no: they did what they thought was right, and I did what I thought was right. I thank Allah, and then the Court, in that order, and go to the gym to train for Ellis.",
           "The papers still call me Cassius Clay. The case is Clay v. United States. I am Muhammad Ali."],
    terms=[("PER CURIAM", "an unsigned opinion for the whole Court")],
    log="June 28, 1971 — Clay v. United States, 8-0. Reversed. I go to the gym.",
    buttons=[dict(text="Continue", target="a27")])

# ---------------------------------------------------------------- review and end
add(id="a27", type="review", title="MY CHRONICLE", photo="ali_rosenberg_1967.jpg",
    buttons=[dict(text="What really happened \u2192", target="a28")])

add(id="a28", type="end", title="WHAT REALLY HAPPENED", photo="ali_upi_1971.jpg",
    lines=["Your route ends here: 1971.",
           "Muhammad Ali beat Jimmy Ellis on July 26, 1971, lost to and then beat Ken Norton in 1973, and beat Joe Frazier in January 1974. On October 30, 1974, in Kinshasa, Zaire, he knocked out George Foreman and was heavyweight champion again, seven and a half years after the title was taken from him in Houston. He beat Frazier a third time in Manila on October 1, 1975. After Elijah Muhammad died in 1975 he left the Nation of Islam for Sunni Islam.",
           "He was diagnosed with Parkinson's disease in 1984. On July 19, 1996, in Atlanta, the city that had licensed him in 1970, he lit the Olympic flame in front of the world. He died on June 3, 2016, in Scottsdale, Arizona, at 74, and is buried in Louisville.",
           "The Supreme Court never ruled on whether his religion made him a conscientious objector. It ruled that the government had to give its reasons. The three and a half years he could not box were at the age when a heavyweight is at his best."],
    buttons=[dict(text="CHOOSE ANOTHER LIFE", target="HOME")])

SLIDES = S
