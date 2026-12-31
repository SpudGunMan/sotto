/* sotto-tts data, written by tools/tts_cdata.py from tts/ (do not edit).
 * The rules: NRL Report 7948 (public domain) as rewritten in tts/lts.py. The lexicon:
 * pronunciations from the CMU Pronouncing Dictionary, Copyright (C) 1993-2015 Carnegie
 * Mellon University, used under its BSD-style licence (notice in the lexicon below).
 * SPDX-License-Identifier: MIT */
#include "sotto_tts.h"

const char sotto_tts_rules[] =
  "#A\n"
  " [A] =AX\n"
  " [ARE] =AA R\n"
  " [AR]O=AX R\n"
  "[AR]#=EH R\n"
  "^[AS]#=EY S\n"
  "[A]WA=AX\n"
  "[AW]=AO\n"
  "[AIR]=EH R\n"
  "[AI]=EY\n"
  "[AY]=EY\n"
  " :[ANY]=EH N IY\n"
  "[A]^+#=EY\n"
  "#:[ALLY]=AX L IY\n"
  " [AL]#=AX L\n"
  "[AGAIN]=AX G EH N\n"
  "#:[AG]E=IH JH\n"
  "[A]^+:#=AE\n"
  " :[A]^+ =EY\n"
  "[A]^%=EY\n"
  " [ARR]=AX R\n"
  "[ARR]=AE R\n"
  " :[AR] =AA R\n"
  "[AR] =ER\n"
  "[AR]=AA R\n"
  "[AIR]=EH R\n"
  "[AI]=EY\n"
  "[AY]=EY\n"
  "[AU]=AO\n"
  "#:[AL] =AX L\n"
  "#:[ALS] =AX L Z\n"
  "[ALK]=AO K\n"
  "[AL]^=AO L\n"
  " :[ABLE]=EY B AX L\n"
  "[ABLE]=AX B AX L\n"
  "[ANG]+=EY N JH\n"
  "[A]=AE\n"
  "#B\n"
  " [BE]^#=B IH\n"
  "[BEING]=B IY IH NG\n"
  " [BOTH] =B OW TH\n"
  " [BUS]#=B IH Z\n"
  "[BUIL]=B IH L\n"
  "[B]=B\n"
  "#C\n"
  " [CH]^=K\n"
  "^E[CH]=K\n"
  "[CH]=CH\n"
  " S[CI]#=S AY\n"
  "[CI]A=SH\n"
  "[CI]O=SH\n"
  "[CI]EN=SH\n"
  "[C]+=S\n"
  "[CK]=K\n"
  "[COM]%=K AH M\n"
  "[C]=K\n"
  "#D\n"
  "#:[DED] =D IH D\n"
  ".E[D] =D\n"
  "#:^E[D] =T\n"
  " [DE]^#=D IH\n"
  " [DO] =D UW\n"
  " [DOES]=D AH Z\n"
  " [DOING]=D UW IH NG\n"
  " [DOW]=D AW\n"
  "[D]G+=\n"
  "[DU]A=JH UW\n"
  "[D]=D\n"
  "#E\n"
  "#:[E] =\n"
  "'^:[E] =\n"
  " :[E] =IY\n"
  "#[ED] =D\n"
  "#:[E]D =\n"
  "[EV]ER=EH V\n"
  "[E]^%=IY\n"
  "[ERI]#=IY R IY\n"
  "[ERI]=EH R IH\n"
  "#:[ER]#=ER\n"
  "[ER]#=EH R\n"
  "[ER]=ER\n"
  " [EVEN]=IY V EH N\n"
  "#:[E]W=\n"
  "@[EW]=UW\n"
  "[EW]=Y UW\n"
  "[E]O=IY\n"
  "#:&[ES] =IH Z\n"
  "#:[E]S =\n"
  "#:[ELY] =L IY\n"
  "#:[EMENT]=M EH N T\n"
  "[EFUL]=F UH L\n"
  "[EE]=IY\n"
  "[EARN]=ER N\n"
  " [EAR]^=ER\n"
  "[EAD]=EH D\n"
  "#:[EA] =IY AX\n"
  "[EA]SU=EH\n"
  "[EA]=IY\n"
  "[EIGH]=EY\n"
  "[EI]=IY\n"
  " [EYE]=AY\n"
  "[EY]=IY\n"
  "[EU]=Y UW\n"
  "[E]=EH\n"
  "#F\n"
  "[FUL]=F UH L\n"
  "[F]=F\n"
  "#G\n"
  "[GIV]=G IH V\n"
  " [G]I^=G\n"
  "[GE]T=G EH\n"
  "SU[GGES]=G JH EH S\n"
  "[GG]=G\n"
  " B#[G]=G\n"
  "[G]+=JH\n"
  "[GREAT]=G R EY T\n"
  "#[GH]=\n"
  "[G]=G\n"
  "#H\n"
  " [HAV]=HH AE V\n"
  " [HERE]=HH IY R\n"
  " [HOUR]=AW ER\n"
  "[HOW]=HH AW\n"
  "[H]#=HH\n"
  "[H]=\n"
  "#I\n"
  " [IN]=IH N\n"
  " [I] =AY\n"
  "[IN]D=AY N\n"
  "[IER]=IY ER\n"
  "#:R[IED]=IY D\n"
  "[IED] =AY D\n"
  "[IEN]=IY EH N\n"
  "[IE]T=AY EH\n"
  " :[I]%=AY\n"
  "[I]%=IY\n"
  "[IE]=IY\n"
  "[I]^+:#=IH\n"
  "[IR]#=AY R\n"
  "[IZ]%=AY Z\n"
  "[IS]%=AY Z\n"
  "[I]D%=AY\n"
  "+^[I]^+=IH\n"
  "[I]T%=AY\n"
  "#:^[I]^+=IH\n"
  "[I]^+=AY\n"
  "[IR]=ER\n"
  "[IGH]=AY\n"
  "[ILD]=AY L D\n"
  "[IGN] =AY N\n"
  "[IGN]^=AY N\n"
  "[IGN]%=AY N\n"
  "[IQUE]=IY K\n"
  "[I]=IH\n"
  "#J\n"
  "[J]=JH\n"
  "#K\n"
  " [K]N=\n"
  "[K]=K\n"
  "#L\n"
  "[LO]C#=L OW\n"
  "L[L]=\n"
  "#:^[L]%=AX L\n"
  "[LEAD]=L IY D\n"
  "[L]=L\n"
  "#M\n"
  "[MOV]=M UW V\n"
  "[M]=M\n"
  "#N\n"
  "E[NG]+=N JH\n"
  "[NG]R=NG G\n"
  "[NG]#=NG G\n"
  "[NGL]%=NG G AX L\n"
  "[NG]=NG\n"
  "[NK]=NG K\n"
  " [NOW] =N AW\n"
  "[N]=N\n"
  "#O\n"
  "[OF] =AX V\n"
  "[OROUGH]=ER OW\n"
  "#:[OR] =ER\n"
  "#:[ORS] =ER Z\n"
  "[OR]=AO R\n"
  " [ONE]=W AH N\n"
  "[OW]=OW\n"
  " [OVER]=OW V ER\n"
  "[OV]=AH V\n"
  "[O]^%=OW\n"
  "[O]^EN=OW\n"
  "[O]^I#=OW\n"
  "[OL]D=OW L\n"
  "[OUGHT]=AO T\n"
  "[OUGH]=AH F\n"
  " [OU]=AW\n"
  "H[OU]S#=AW\n"
  "[OUS]=AX S\n"
  "[OUR]=AO R\n"
  "[OULD]=UH D\n"
  "^[OU]^L=AH\n"
  "[OUP]=UW P\n"
  "[OU]=AW\n"
  "[OY]=OY\n"
  "[OING]=OW IH NG\n"
  "[OI]=OY\n"
  "[OOR]=AO R\n"
  "[OOK]=UH K\n"
  "[OOD]=UH D\n"
  "[OO]=UW\n"
  "[O]E=OW\n"
  "[O] =OW\n"
  "[OA]=OW\n"
  " [ONLY]=OW N L IY\n"
  " [ONCE]=W AH N S\n"
  "[ON'T]=OW N T\n"
  "C[O]N=AA\n"
  "[O]NG=AO\n"
  " :^[O]N=AH\n"
  "I[ON]=AX N\n"
  "#:[ON] =AX N\n"
  "#^[ON]=AX N\n"
  "[O]ST =OW\n"
  "[OF]^=AO F\n"
  "[OTHER]=AH DH ER\n"
  "[OSS] =AO S\n"
  "#:^[OM]=AH M\n"
  "[O]=AA\n"
  "#P\n"
  "[PH]=F\n"
  "[PEOP]=P IY P\n"
  "[POW]=P AW\n"
  "[PUT] =P UH T\n"
  "[P]=P\n"
  "#Q\n"
  "[QUAR]=K W AO R\n"
  "[QU]=K W\n"
  "[Q]=K\n"
  "#R\n"
  " [RE]^#=R IY\n"
  "[R]=R\n"
  "#S\n"
  "[SH]=SH\n"
  "#[SION]=ZH AX N\n"
  "[SOME]=S AH M\n"
  "#[SUR]#=ZH ER\n"
  "[SUR]#=SH ER\n"
  "#[SU]#=ZH UW\n"
  "#[SSU]#=SH UW\n"
  "#[SED] =Z D\n"
  "#[S]#=Z\n"
  "[SAID]=S EH D\n"
  "^[SION]=SH AX N\n"
  "[S]S=\n"
  ".[S] =Z\n"
  "#:.E[S] =Z\n"
  "#:^##[S] =Z\n"
  "#:^#[S] =S\n"
  "U[S] =S\n"
  " :#[S] =Z\n"
  " [SCH]=S K\n"
  "[S]C+=\n"
  "#[SM]=Z M\n"
  "#[SN]'=Z AX N\n"
  "[S]=S\n"
  "#T\n"
  " [THE] =DH AX\n"
  "[TO] =T UW\n"
  "[THAT] =DH AE T\n"
  " [THIS] =DH IH S\n"
  " [THEY]=DH EY\n"
  " [THERE]=DH EH R\n"
  "[THER]=DH ER\n"
  "[THEIR]=DH EH R\n"
  " [THAN] =DH AE N\n"
  " [THEM] =DH EH M\n"
  "[THESE] =DH IY Z\n"
  " [THEN]=DH EH N\n"
  "[THROUGH]=TH R UW\n"
  "[THOSE]=DH OW Z\n"
  "[THOUGH] =DH OW\n"
  " [THUS]=DH AH S\n"
  "[TH]=TH\n"
  "#:[TED] =T IH D\n"
  "[TCH]=CH\n"
  "S[TI]#N=CH\n"
  "[TI]O=SH\n"
  "[TI]A=SH\n"
  "[TIEN]=SH AX N\n"
  "[TUR]#=CH ER\n"
  "[TU]A=CH UW\n"
  " [TWO]=T UW\n"
  "[T]=T\n"
  "#U\n"
  " [UN]I=Y UW N\n"
  " [UN]=AH N\n"
  " [UPON]=AX P AO N\n"
  "@[UR]#=UH R\n"
  "[UR]#=Y UH R\n"
  "[UR]=ER\n"
  "[U]^ =AH\n"
  "[U]^^=AH\n"
  "[UY]=AY\n"
  " G[U]#=\n"
  "G[U]%=\n"
  "G[U]#=W\n"
  "#N[U]=Y UW\n"
  "@[U]=UW\n"
  "[U]=Y UW\n"
  "#V\n"
  "[VIEW]=V Y UW\n"
  "[V]=V\n"
  "#W\n"
  " [WERE]=W ER\n"
  "[WA]S=W AA\n"
  "[WA]T=W AA\n"
  "[WHERE]=W EH R\n"
  "[WHAT]=W AA T\n"
  "[WHOL]=HH OW L\n"
  "[WHO]=HH UW\n"
  "[WH]=W\n"
  "[WAR]=W AO R\n"
  "[WOR]^=W ER\n"
  "[WR]=R\n"
  "[W]=W\n"
  "#X\n"
  "[X]=K S\n"
  "#Y\n"
  "[YOUNG]=Y AH NG\n"
  " [YOU]=Y UW\n"
  " [YES]=Y EH S\n"
  " [Y]=Y\n"
  "#:^[Y] =IY\n"
  "#:^[Y]I=IY\n"
  " :[Y] =AY\n"
  " :[Y]#=AY\n"
  " :[Y]^+:#=IH\n"
  " :[Y]^#=AY\n"
  "[Y]=IH\n"
  "#Z\n"
  "[Z]=Z\n";

const char sotto_tts_lexicon[] =
  "; sotto-tts lexicon, written by tools/tts_lexicon.py. Pronunciations from the CMU\n"
  "; Pronouncing Dictionary, Copyright (C) 1993-2015 Carnegie Mellon University, used\n"
  "; under its BSD-style licence (redistribution with this notice permitted).\n"
  "a AH0\n"
  "ability AH0 B IH1 L AH0 T IY2\n"
  "able EY1 B AH0 L\n"
  "about AH0 B AW1 T\n"
  "above AH0 B AH1 V\n"
  "absolutely AE2 B S AH0 L UW1 T L IY0\n"
  "accident AE1 K S AH0 D AH0 N T\n"
  "according AH0 K AO1 R D IH0 NG\n"
  "account AH0 K AW1 N T\n"
  "accounts AH0 K AW1 N T S\n"
  "across AH0 K R AO1 S\n"
  "action AE1 K SH AH0 N\n"
  "actions AE1 K SH AH0 N Z\n"
  "activities AE0 K T IH1 V AH0 T IY0 Z\n"
  "actual AE1 K CH AH0 W AH0 L\n"
  "added AE1 D AH0 D\n"
  "addition AH0 D IH1 SH AH0 N\n"
  "additional AH0 D IH1 SH AH0 N AH0 L\n"
  "adult AH0 D AH1 L T\n"
  "advanced AH0 D V AE1 N S T\n"
  "advice AE0 D V AY1 S\n"
  "afraid AH0 F R EY1 D\n"
  "africa AE1 F R AH0 K AA0\n"
  "african AE1 F R AH0 K AH0 N\n"
  "after AE1 F T ER0\n"
  "afternoon AE2 F T ER0 N UW1 N\n"
  "again AH0 G EH1 N\n"
  "agency EY1 JH AH0 N S IY0\n"
  "agent EY1 JH AH0 N T\n"
  "ago AH0 G OW1\n"
  "agree AH0 G R IY1\n"
  "agreed AH0 G R IY1 D\n"
  "agreement AH0 G R IY1 M AH0 N T\n"
  "ahead AH0 HH EH1 D\n"
  "aitch EY1 CH\n"
  "album AE1 L B AH0 M\n"
  "alert AH0 L ER1 T\n"
  "alfa AE1 L F AH0\n"
  "alive AH0 L AY1 V\n"
  "allow AH0 L AW1\n"
  "allowed AH0 L AW1 D\n"
  "alternative AO0 L T ER1 N AH0 T IH0 V\n"
  "always AO1 L W EY2 Z\n"
  "amateur AE1 M AH0 T ER2\n"
  "amazing AH0 M EY1 Z IH0 NG\n"
  "america AH0 M EH1 R AH0 K AH0\n"
  "american AH0 M EH1 R AH0 K AH0 N\n"
  "americans AH0 M EH1 R AH0 K AH0 N Z\n"
  "among AH0 M AH1 NG\n"
  "amount AH0 M AW1 N T\n"
  "analysis AH0 N AE1 L AH0 S AH0 S\n"
  "angeles AE1 N JH AH0 L IH0 S\n"
  "animal AE1 N AH0 M AH0 L\n"
  "animals AE1 N AH0 M AH0 L Z\n"
  "announced AH0 N AW1 N S T\n"
  "annual AE1 N Y UW0 AH0 L\n"
  "another AH0 N AH1 DH ER0\n"
  "answer AE1 N S ER0\n"
  "antenna AE0 N T EH1 N AH0\n"
  "anti AE1 N T IY2\n"
  "anyone EH1 N IY0 W AH2 N\n"
  "apart AH0 P AA1 R T\n"
  "apparently AH0 P EH1 R AH0 N T L IY0\n"
  "appear AH0 P IH1 R\n"
  "appeared AH0 P IH1 R D\n"
  "appears AH0 P IH1 R Z\n"
  "apple AE1 P AH0 L\n"
  "application AE2 P L AH0 K EY1 SH AH0 N\n"
  "apply AH0 P L AY1\n"
  "appreciate AH0 P R IY1 SH IY0 EY2 T\n"
  "approach AH0 P R OW1 CH\n"
  "april EY1 P R AH0 L\n"
  "ar AA1 R\n"
  "areas EH1 R IY0 AH0 Z\n"
  "around ER0 AW1 N D\n"
  "arrived ER0 AY1 V D\n"
  "assistant AH0 S IH1 S T AH0 N T\n"
  "associated AH0 S OW1 S IY0 EY2 T IH0 D\n"
  "association AH0 S OW2 S IY0 EY1 SH AH0 N\n"
  "attack AH0 T AE1 K\n"
  "attempt AH0 T EH1 M P T\n"
  "attention AH0 T EH1 N SH AH0 N\n"
  "audience AA1 D IY0 AH0 N S\n"
  "august AA1 G AH0 S T\n"
  "australia AO0 S T R EY1 L Y AH0\n"
  "australian AO0 S T R EY1 L Y AH0 N\n"
  "author AO1 TH ER0\n"
  "authority AH0 TH AO1 R AH0 T IY0\n"
  "available AH0 V EY1 L AH0 B AH0 L\n"
  "average AE1 V ER0 IH0 JH\n"
  "avoid AH0 V OY1 D\n"
  "aware AH0 W EH1 R\n"
  "awesome AA1 S AH0 M\n"
  "ay EY1\n"
  "b B IY1\n"
  "balance B AE1 L AH0 N S\n"
  "battery B AE1 T ER0 IY0\n"
  "bear B EH1 R\n"
  "beautiful B Y UW1 T AH0 F AH0 L\n"
  "beauty B Y UW1 T IY0\n"
  "bee B IY1\n"
  "been B IH1 N\n"
  "beer B IH1 R\n"
  "benefit B EH1 N AH0 F IH0 T\n"
  "benefits B EH1 N AH0 F IH0 T S\n"
  "better B EH1 T ER0\n"
  "between B IH0 T W IY1 N\n"
  "beyond B IH0 AA1 N D\n"
  "biggest B IH1 G AH0 S T\n"
  "billion B IH1 L Y AH0 N\n"
  "blog B L AO1 G\n"
  "blood B L AH1 D\n"
  "blowfang B L OW1 F AE2 NG\n"
  "board B AO1 R D\n"
  "boys B OY1 Z\n"
  "bravo B R AA1 V OW0\n"
  "break B R EY1 K\n"
  "breaking B R EY1 K IH0 NG\n"
  "bringing B R IH1 NG IH0 NG\n"
  "britain B R IH1 T AH0 N\n"
  "british B R IH1 T IH0 SH\n"
  "broken B R OW1 K AH0 N\n"
  "brown B R AW1 N\n"
  "budget B AH1 JH IH0 T\n"
  "business B IH1 Z N AH0 S\n"
  "busy B IH1 Z IY0\n"
  "buy B AY1\n"
  "by B AY1\n"
  "c S IY1\n"
  "california K AE2 L AH0 F AO1 R N Y AH0\n"
  "call K AO1 L\n"
  "calling K AO1 L IH0 NG\n"
  "camera K AE1 M ER0 AH0\n"
  "campaign K AE0 M P EY1 N\n"
  "canada K AE1 N AH0 D AH0\n"
  "canadian K AH0 N EY1 D IY0 AH0 N\n"
  "capacity K AH0 P AE1 S AH0 T IY0\n"
  "captain K AE1 P T AH0 N\n"
  "career K ER0 IH1 R\n"
  "centre S EH1 N T ER0\n"
  "century S EH1 N CH ER0 IY0\n"
  "certain S ER1 T AH0 N\n"
  "certainly S ER1 T AH0 N L IY0\n"
  "chairman CH EH1 R M AH0 N\n"
  "challenge CH AE1 L AH0 N JH\n"
  "channel CH AE1 N AH0 L\n"
  "character K EH1 R IH0 K T ER0\n"
  "characters K AE1 R AH0 K T ER0 Z\n"
  "charlie CH AA1 R L IY0\n"
  "chicago SH AH0 K AA1 G OW2\n"
  "children CH IH1 L D R AH0 N\n"
  "china CH AY1 N AH0\n"
  "chinese CH AY0 N IY1 Z\n"
  "chris K R IH1 S\n"
  "christ K R AY1 S T\n"
  "christian K R IH1 S CH AH0 N\n"
  "christmas K R IH1 S M AH0 S\n"
  "cities S IH1 T IY0 Z\n"
  "citizens S IH1 T AH0 Z AH0 N Z\n"
  "city S IH1 T IY0\n"
  "civil S IH1 V AH0 L\n"
  "clear K L IH1 R\n"
  "clearly K L IH1 R L IY0\n"
  "climate K L AY1 M AH0 T\n"
  "clothes K L OW1 DH Z\n"
  "collection K AH0 L EH1 K SH AH0 N\n"
  "college K AA1 L IH0 JH\n"
  "color K AH1 L ER0\n"
  "coming K AH1 M IH0 NG\n"
  "command K AH0 M AE1 N D\n"
  "commercial K AH0 M ER1 SH AH0 L\n"
  "commission K AH0 M IH1 SH AH0 N\n"
  "committee K AH0 M IH1 T IY0\n"
  "common K AA1 M AH0 N\n"
  "communities K AH0 M Y UW1 N AH0 T IY0 Z\n"
  "community K AH0 M Y UW1 N AH0 T IY0\n"
  "companies K AH1 M P AH0 N IY2 Z\n"
  "company K AH1 M P AH0 N IY2\n"
  "compared K AH0 M P EH1 R D\n"
  "competition K AA2 M P AH0 T IH1 SH AH0 N\n"
  "complete K AH0 M P L IY1 T\n"
  "completed K AH0 M P L IY1 T AH0 D\n"
  "completely K AH0 M P L IY1 T L IY0\n"
  "computer K AH0 M P Y UW1 T ER0\n"
  "concerned K AH0 N S ER1 N D\n"
  "condition K AH0 N D IH1 SH AH0 N\n"
  "conditions K AH0 N D IH1 SH AH0 N Z\n"
  "conference K AA1 N F ER0 AH0 N S\n"
  "congress K AA1 NG G R AH0 S\n"
  "connection K AH0 N EH1 K SH AH0 N\n"
  "consider K AH0 N S IH1 D ER0\n"
  "considered K AH0 N S IH1 D ER0 D\n"
  "construction K AH0 N S T R AH1 K SH AH0 N\n"
  "continue K AH0 N T IH1 N Y UW0\n"
  "continued K AH0 N T IH1 N Y UW0 D\n"
  "continues K AH0 N T IH1 N Y UW0 Z\n"
  "control K AH0 N T R OW1 L\n"
  "conversation K AA2 N V ER0 S EY1 SH AH0 N\n"
  "copy K AA1 P IY0\n"
  "correct K ER0 EH1 K T\n"
  "cost K AA1 S T\n"
  "council K AW1 N S AH0 L\n"
  "countries K AH1 N T R IY0 Z\n"
  "country K AH1 N T R IY0\n"
  "covered K AH1 V ER0 D\n"
  "create K R IY0 EY1 T\n"
  "created K R IY0 EY1 T AH0 D\n"
  "criminal K R IH1 M AH0 N AH0 L\n"
  "crowd K R AW1 D\n"
  "cue K Y UW1\n"
  "current K ER1 AH0 N T\n"
  "currently K ER1 AH0 N T L IY0\n"
  "d D IY1\n"
  "damn D AE1 M\n"
  "data D EY1 T AH0\n"
  "david D EY1 V IH0 D\n"
  "days D EY1 Z\n"
  "dear D IH1 R\n"
  "death D EH1 TH\n"
  "dee D IY1\n"
  "definitely D EH1 F AH0 N AH0 T L IY0\n"
  "degree D IH0 G R IY1\n"
  "delta D EH1 L T AH0\n"
  "democratic D EH2 M AH0 K R AE1 T IH0 K\n"
  "department D IH0 P AA1 R T M AH0 N T\n"
  "described D IH0 S K R AY1 B D\n"
  "description D IH0 S K R IH1 P SH AH0 N\n"
  "despite D IH0 S P AY1 T\n"
  "develop D IH0 V EH1 L AH0 P\n"
  "developed D IH0 V EH1 L AH0 P T\n"
  "development D IH0 V EH1 L AH0 P M AH0 N T\n"
  "difference D IH1 F ER0 AH0 N S\n"
  "different D IH1 F ER0 AH0 N T\n"
  "difficult D IH1 F AH0 K AH0 L T\n"
  "direction D ER0 EH1 K SH AH0 N\n"
  "directly D ER0 EH1 K T L IY0\n"
  "discovered D IH0 S K AH1 V ER0 D\n"
  "discussion D IH0 S K AH1 SH AH0 N\n"
  "distance D IH1 S T AH0 N S\n"
  "dog D AO1 G\n"
  "dollars D AA1 L ER0 Z\n"
  "done D AH1 N\n"
  "doubleyou D AH1 B AH0 L Y UW0\n"
  "doubt D AW1 T\n"
  "dr D R AY1 V\n"
  "duplex D UW1 P L EH2 K S\n"
  "duty D UW1 T IY0\n"
  "easily IY1 Z AH0 L IY0\n"
  "easy IY1 Z IY0\n"
  "echo EH1 K OW0\n"
  "economic EH2 K AH0 N AA1 M IH0 K\n"
  "economy IH0 K AA1 N AH0 M IY0\n"
  "edition AH0 D IH1 SH AH0 N\n"
  "education EH2 JH AH0 K EY1 SH AH0 N\n"
  "ee IY1\n"
  "ef EH1 F\n"
  "effect IH0 F EH1 K T\n"
  "effective IH0 F EH1 K T IH0 V\n"
  "effects IH0 F EH1 K T S\n"
  "effort EH1 F ER0 T\n"
  "efforts EH1 F ER0 T S\n"
  "eight EY1 T\n"
  "eighteen EY0 T IY1 N\n"
  "eighty EY1 T IY0\n"
  "el EH1 L\n"
  "election IH0 L EH1 K SH AH0 N\n"
  "electric IH0 L EH1 K T R IH0 K\n"
  "elements EH1 L AH0 M AH0 N T S\n"
  "eleven IH0 L EH1 V AH0 N\n"
  "em EH1 M\n"
  "emergency IH0 M ER1 JH AH0 N S IY0\n"
  "employees EH0 M P L OY1 IY0 Z\n"
  "en EH1 N\n"
  "enemy EH1 N AH0 M IY0\n"
  "engine EH1 N JH AH0 N\n"
  "engineering EH1 N JH AH0 N IH1 R IH0 NG\n"
  "england IH1 NG G L AH0 N D\n"
  "english IH1 NG G L IH0 SH\n"
  "enough IH0 N AH1 F\n"
  "ensure EH0 N SH UH1 R\n"
  "entered EH1 N T ER0 D\n"
  "entire IH0 N T AY1 ER0\n"
  "entirely IH0 N T AY1 ER0 L IY0\n"
  "environment IH0 N V AY1 R AH0 N M AH0 N T\n"
  "environmental IH0 N V AY2 R AH0 N M EH1 N T AH0 L\n"
  "episode EH1 P AH0 S OW2 D\n"
  "equipment IH0 K W IH1 P M AH0 N T\n"
  "es EH1 S\n"
  "especially AH0 S P EH1 SH L IY0\n"
  "established IH0 S T AE1 B L IH0 SH T\n"
  "estate IH0 S T EY1 T\n"
  "etc EH2 T S EH1 T ER0 AH0\n"
  "europe Y UH1 R AH0 P\n"
  "european Y UH2 R AH0 P IY1 AH0 N\n"
  "even IY1 V IH0 N\n"
  "evening IY1 V N IH0 NG\n"
  "eventually IH0 V EH1 N CH AH0 W AH0 L IY0\n"
  "everybody EH1 V R IY0 B AA2 D IY0\n"
  "everyone EH1 V R IY0 W AH2 N\n"
  "everything EH1 V R IY0 TH IH2 NG\n"
  "evidence EH1 V AH0 D AH0 N S\n"
  "evil IY1 V AH0 L\n"
  "ex EH1 K S\n"
  "exactly IH0 G Z AE1 K T L IY0\n"
  "example IH0 G Z AE1 M P AH0 L\n"
  "excellent EH1 K S AH0 L AH0 N T\n"
  "except IH0 K S EH1 P T\n"
  "exchange IH0 K S CH EY1 N JH\n"
  "excited IH0 K S AY1 T AH0 D\n"
  "executive IH0 G Z EH1 K Y AH0 T IH0 V\n"
  "exist IH0 G Z IH1 S T\n"
  "existing IH0 G Z IH1 S T IH0 NG\n"
  "expect IH0 K S P EH1 K T\n"
  "expected IH0 K S P EH1 K T AH0 D\n"
  "experience IH0 K S P IH1 R IY0 AH0 N S\n"
  "explain IH0 K S P L EY1 N\n"
  "extra EH1 K S T R AH0\n"
  "eye AY1\n"
  "eyes AY1 Z\n"
  "f EH1 F\n"
  "facebook F EY1 S B UH2 K\n"
  "failure F EY1 L Y ER0\n"
  "families F AE1 M AH0 L IY0 Z\n"
  "family F AE1 M AH0 L IY0\n"
  "famous F EY1 M AH0 S\n"
  "fashion F AE1 SH AH0 N\n"
  "father F AA1 DH ER0\n"
  "favorite F EY1 V ER0 IH0 T\n"
  "fear F IH1 R\n"
  "february F EH1 B Y AH0 W EH2 R IY0\n"
  "female F IY1 M EY2 L\n"
  "fifteen F IH0 F T IY1 N\n"
  "fifty F IH1 F T IY0\n"
  "figure F IH1 G Y ER0\n"
  "figures F IH1 G Y ER0 Z\n"
  "final F AY1 N AH0 L\n"
  "finally F AY1 N AH0 L IY0\n"
  "finish F IH1 N IH0 SH\n"
  "five F AY1 V\n"
  "fixed F IH1 K S T\n"
  "florida F L AO1 R AH0 D AH0\n"
  "focus F OW1 K AH0 S\n"
  "food F UW1 D\n"
  "foot F UH1 T\n"
  "football F UH1 T B AO2 L\n"
  "foreign F AO1 R AH0 N\n"
  "forest F AO1 R AH0 S T\n"
  "forever F ER0 EH1 V ER0\n"
  "forty F AO1 R T IY0\n"
  "forward F AO1 R W ER0 D\n"
  "four F AO1 R\n"
  "fourteen F AO1 R T IY1 N\n"
  "foxtrot F AA1 K S T R AA2 T\n"
  "frequency F R IY1 K W AH0 N S IY0\n"
  "friday F R AY1 D IY0\n"
  "friend F R EH1 N D\n"
  "friends F R EH1 N D Z\n"
  "from F R AH1 M\n"
  "fuel F Y UW1 AH0 L\n"
  "function F AH1 NG K SH AH0 N\n"
  "fusotto F Y UW1 S AA2 T OW0\n"
  "g JH IY1\n"
  "garden G AA1 R D AH0 N\n"
  "gas G AE1 S\n"
  "gee JH IY1\n"
  "generation JH EH2 N ER0 EY1 SH AH0 N\n"
  "george JH AO1 R JH\n"
  "german JH ER1 M AH0 N\n"
  "germany JH ER1 M AH0 N IY0\n"
  "gigahertz G IH1 G AH0 HH ER2 T S\n"
  "given G IH1 V AH0 N\n"
  "global G L OW1 B AH0 L\n"
  "golf G AA1 L F\n"
  "gone G AO1 N\n"
  "gonna G AA1 N AH0\n"
  "gotta G AA1 T AH0\n"
  "government G AH1 V ER0 M AH0 N T\n"
  "greatest G R EY1 T AH0 S T\n"
  "guy G AY1\n"
  "guys G AY1 Z\n"
  "h EY1 CH\n"
  "half HH AE1 F\n"
  "happen HH AE1 P AH0 N\n"
  "happened HH AE1 P AH0 N D\n"
  "happening HH AE1 P AH0 N IH0 NG\n"
  "happens HH AE1 P AH0 N Z\n"
  "harry HH EH1 R IY0\n"
  "health HH EH1 L TH\n"
  "healthy HH EH1 L TH IY0\n"
  "heard HH ER1 D\n"
  "heart HH AA1 R T\n"
  "heavy HH EH1 V IY0\n"
  "herself HH ER0 S EH1 L F\n"
  "hertz HH EH1 R T S\n"
  "hey HH EY1\n"
  "hi HH AY1\n"
  "highest HH AY1 AH0 S T\n"
  "history HH IH1 S T ER0 IY0\n"
  "holy HH OW1 L IY0\n"
  "honest AA1 N AH0 S T\n"
  "hotel HH OW0 T EH1 L\n"
  "hours AW1 ER0 Z\n"
  "house HH AW1 S\n"
  "houses HH AW1 S AH0 Z\n"
  "http EY2 CH T IY2 T IY2 P IY1\n"
  "human HH Y UW1 M AH0 N\n"
  "hundred HH AH1 N D R AH0 D\n"
  "husband HH AH1 Z B AH0 N D\n"
  "idea AY0 D IY1 AH0\n"
  "ideas AY0 D IY1 AH0 Z\n"
  "imagine IH2 M AE1 JH AH0 N\n"
  "immediately IH2 M IY1 D IY2 AH0 T L IY0\n"
  "important IH2 M P AO1 R T AH0 N T\n"
  "impossible IH2 M P AA1 S AH0 B AH0 L\n"
  "improve IH2 M P R UW1 V\n"
  "inc IH1 NG K\n"
  "increase IH2 N K R IY1 S\n"
  "increased IH2 N K R IY1 S T\n"
  "independent IH2 N D IH0 P EH1 N D AH0 N T\n"
  "india IH1 N D IY0 AH0\n"
  "indian IH1 N D IY0 AH0 N\n"
  "individual IH2 N D AH0 V IH1 JH AH0 W AH0 L\n"
  "individuals IH2 N D AH0 V IH1 JH AH0 W AH0 L Z\n"
  "industrial IH2 N D AH1 S T R IY0 AH0 L\n"
  "industry IH1 N D AH0 S T R IY0\n"
  "influence IH1 N F L UW0 AH0 N S\n"
  "injury IH1 N JH ER0 IY0\n"
  "institute IH1 N S T AH0 T UW2 T\n"
  "insurance IH2 N SH UH1 R AH0 N S\n"
  "intelligence IH2 N T EH1 L AH0 JH AH0 N S\n"
  "interest IH1 N T R AH0 S T\n"
  "interested IH1 N T R AH0 S T IH0 D\n"
  "interesting IH1 N T R AH0 S T IH0 NG\n"
  "international IH2 N T ER0 N AE1 SH AH0 N AH0 L\n"
  "internet IH1 N T ER0 N EH2 T\n"
  "interview IH1 N T ER0 V Y UW2\n"
  "introduced IH2 N T R AH0 D UW1 S T\n"
  "investigation IH2 N V EH2 S T AH0 G EY1 SH AH0 N\n"
  "investment IH2 N V EH1 S T M AH0 N T\n"
  "iron AY1 ER0 N\n"
  "island AY1 L AH0 N D\n"
  "israel IH1 Z R IY0 AH0 L\n"
  "issues IH1 SH UW0 Z\n"
  "items AY1 T AH0 M Z\n"
  "j JH EY1\n"
  "january JH AE1 N Y UW0 EH2 R IY0\n"
  "japan JH AH0 P AE1 N\n"
  "japanese JH AE2 P AH0 N IY1 Z\n"
  "jay JH EY1\n"
  "jesus JH IY1 Z AH0 S\n"
  "journal JH ER1 N AH0 L\n"
  "juliett JH UW1 L IY0 EH2 T\n"
  "july JH UW2 L AY1\n"
  "k K EY1\n"
  "kay K EY1\n"
  "kilo K IY1 L OW2\n"
  "kilohertz K IH1 L AH0 HH ER2 T S\n"
  "kilometers K AH0 L AA1 M AH2 T ER0 Z\n"
  "knowledge N AA1 L AH0 JH\n"
  "l EH1 L\n"
  "la L AA1\n"
  "labor L EY1 B ER0\n"
  "labour L EY1 B ER0\n"
  "largest L AA1 R JH AH0 S T\n"
  "latest L EY1 T AH0 S T\n"
  "legal L IY1 G AH0 L\n"
  "level L EH1 V AH0 L\n"
  "levels L EH1 V AH0 L Z\n"
  "library L AY1 B R EH0 R IY2\n"
  "lima L IY1 M AH0\n"
  "limit L IH1 M AH0 T\n"
  "listen L IH1 S AH0 N\n"
  "living L IH1 V IH0 NG\n"
  "located L OW1 K EY2 T AH0 D\n"
  "lol L AO1 L\n"
  "los L OW1 S\n"
  "lose L UW1 Z\n"
  "losing L UW1 Z IH0 NG\n"
  "lost L AO1 S T\n"
  "louis L UW1 IH0 S\n"
  "low L OW1\n"
  "m EH1 M\n"
  "machine M AH0 SH IY1 N\n"
  "magazine M AE1 G AH0 Z IY2 N\n"
  "major M EY1 JH ER0\n"
  "majority M AH0 JH AO1 R AH0 T IY0\n"
  "management M AE1 N AH0 JH M AH0 N T\n"
  "market M AA1 R K AH0 T\n"
  "marketing M AA1 R K AH0 T IH0 NG\n"
  "marriage M EH1 R IH0 JH\n"
  "married M EH1 R IY0 D\n"
  "mary M EH1 R IY0\n"
  "material M AH0 T IH1 R IY0 AH0 L\n"
  "materials M AH0 T IH1 R IY0 AH0 L Z\n"
  "maybe M EY1 B IY0\n"
  "meant M EH1 N T\n"
  "media M IY1 D IY0 AH0\n"
  "medicine M EH1 D AH0 S AH0 N\n"
  "megahertz M EH1 G AH0 HH ER0 T S\n"
  "memory M EH1 M ER0 IY0\n"
  "mentioned M EH1 N SH AH0 N D\n"
  "message M EH1 S AH0 JH\n"
  "messages M EH1 S AH0 JH AH0 Z\n"
  "method M EH1 TH AH0 D\n"
  "mexico M EH1 K S AH0 K OW2\n"
  "michael M AY1 K AH0 L\n"
  "mike M AY1 K\n"
  "military M IH1 L AH0 T EH2 R IY0\n"
  "million M IH1 L Y AH0 N\n"
  "minute M IH1 N AH0 T\n"
  "minutes M IH1 N AH0 T S\n"
  "mission M IH1 SH AH0 N\n"
  "mobile M OW1 B AH0 L\n"
  "mode M OW1 D\n"
  "model M AA1 D AH0 L\n"
  "models M AA1 D AH0 L Z\n"
  "moment M OW1 M AH0 N T\n"
  "mostly M OW1 S T L IY0\n"
  "mountain M AW1 N T AH0 N\n"
  "movement M UW1 V M AH0 N T\n"
  "movies M UW1 V IY0 Z\n"
  "mr M IH1 S T ER0\n"
  "mrs M IH1 S IH0 Z\n"
  "multiple M AH1 L T AH0 P AH0 L\n"
  "museum M Y UW0 Z IY1 AH0 M\n"
  "n EH1 N\n"
  "national N AE1 SH AH0 N AH0 L\n"
  "nature N EY1 CH ER0\n"
  "near N IH1 R\n"
  "nearly N IH1 R L IY0\n"
  "necessary N EH1 S AH0 S EH2 R IY0\n"
  "negative N EH1 G AH0 T IH0 V\n"
  "network N EH1 T W ER2 K\n"
  "nine N AY1 N\n"
  "niner N AY1 N ER0\n"
  "nineteen N AY1 N T IY1 N\n"
  "ninety N AY1 N T IY0\n"
  "nobody N OW1 B AA2 D IY2\n"
  "non N AA1 N\n"
  "none N AH1 N\n"
  "nothing N AH1 TH IH0 NG\n"
  "notice N OW1 T AH0 S\n"
  "november N OW0 V EH1 M B ER0\n"
  "nuclear N UW1 K L IY0 ER0\n"
  "obama OW2 B AA1 M AH0\n"
  "obviously AA1 B V IY0 AH0 S L IY0\n"
  "ocean OW1 SH AH0 N\n"
  "offered AO1 F ER0 D\n"
  "official AH0 F IH1 SH AH0 L\n"
  "offset AO0 F S EH1 T\n"
  "often AO1 F AH0 N\n"
  "oh OW1\n"
  "ok OW1 K EY1\n"
  "okay OW2 K EY1\n"
  "one W AH1 N\n"
  "online AO1 N L AY2 N\n"
  "open OW1 P AH0 N\n"
  "opened OW1 P AH0 N D\n"
  "opening OW1 P AH0 N IH0 NG\n"
  "operation AA2 P ER0 EY1 SH AH0 N\n"
  "opinion AH0 P IH1 N Y AH0 N\n"
  "opportunity AA2 P ER0 T UW1 N AH0 T IY0\n"
  "ordered AO1 R D ER0 D\n"
  "organization AO2 R G AH0 N AH0 Z EY1 SH AH0 N\n"
  "original ER0 IH1 JH AH0 N AH0 L\n"
  "oscar AO1 S K ER0\n"
  "out AW1 T\n"
  "over OW1 V ER0\n"
  "p P IY1\n"
  "pacific P AH0 S IH1 F IH0 K\n"
  "papa P AA1 P AH2\n"
  "parents P EH1 R AH0 N T S\n"
  "parliament P AA1 R L AH0 M AH0 N T\n"
  "particular P ER0 T IH1 K Y AH0 L ER0\n"
  "particularly P AA2 R T IH1 K Y AH0 L ER0 L IY0\n"
  "parties P AA1 R T IY0 Z\n"
  "pee P IY1\n"
  "percent P ER0 S EH1 N T\n"
  "perfect P ER0 F EH1 K T\n"
  "performance P ER0 F AO1 R M AH0 N S\n"
  "perhaps P ER0 HH AE1 P S\n"
  "period P IH1 R IY0 AH0 D\n"
  "personal P ER1 S IH0 N AH0 L\n"
  "photo F OW1 T OW2\n"
  "photos F OW1 T OW2 Z\n"
  "physical F IH1 Z IH0 K AH0 L\n"
  "played P L EY1 D\n"
  "plays P L EY1 Z\n"
  "please P L IY1 Z\n"
  "point P OY1 N T\n"
  "police P AH0 L IY1 S\n"
  "policies P AA1 L AH0 S IY0 Z\n"
  "policy P AA1 L AH0 S IY0\n"
  "political P AH0 L IH1 T AH0 K AH0 L\n"
  "politics P AA1 L AH0 T IH2 K S\n"
  "poor P UW1 R\n"
  "popular P AA1 P Y AH0 L ER0\n"
  "population P AA2 P Y AH0 L EY1 SH AH0 N\n"
  "position P AH0 Z IH1 SH AH0 N\n"
  "positive P AA1 Z AH0 T IH0 V\n"
  "possible P AA1 S AH0 B AH0 L\n"
  "possibly P AA1 S AH0 B L IY0\n"
  "posted P OW1 S T IH0 D\n"
  "potential P AH0 T EH1 N SH AH0 L\n"
  "power P AW1 ER0\n"
  "powerful P AW1 ER0 F AH0 L\n"
  "prepared P R IY0 P EH1 R D\n"
  "presence P R EH1 Z AH0 N S\n"
  "present P R EH1 Z AH0 N T\n"
  "presented P R IY0 Z EH1 N T IH0 D\n"
  "president P R EH1 Z AH0 D EH2 N T\n"
  "pressure P R EH1 SH ER0\n"
  "pretty P R IH1 T IY0\n"
  "prevent P R IH0 V EH1 N T\n"
  "previous P R IY1 V IY0 AH0 S\n"
  "previously P R IY1 V IY0 AH0 S L IY0\n"
  "primary P R AY1 M EH2 R IY0\n"
  "prior P R AY1 ER0\n"
  "private P R AY1 V AH0 T\n"
  "probably P R AA1 B AH0 B L IY2\n"
  "problem P R AA1 B L AH0 M\n"
  "problems P R AA1 B L AH0 M Z\n"
  "produce P R AH0 D UW1 S\n"
  "produced P R AH0 D UW1 S T\n"
  "production P R AH0 D AH1 K SH AH0 N\n"
  "professional P R AH0 F EH1 SH AH0 N AH0 L\n"
  "professor P R AH0 F EH1 S ER0\n"
  "profile P R OW1 F AY2 L\n"
  "program P R OW1 G R AE2 M\n"
  "programs P R OW1 G R AE2 M Z\n"
  "promise P R AA1 M AH0 S\n"
  "proper P R AA1 P ER0\n"
  "proposed P R AH0 P OW1 Z D\n"
  "protect P R AH0 T EH1 K T\n"
  "protection P R AH0 T EH1 K SH AH0 N\n"
  "prove P R UW1 V\n"
  "provide P R AH0 V AY1 D\n"
  "provided P R AH0 V AY1 D IH0 D\n"
  "provides P R AH0 V AY1 D Z\n"
  "providing P R AH0 V AY1 D IH0 NG\n"
  "pull P UH1 L\n"
  "purchase P ER1 CH AH0 S\n"
  "purpose P ER1 P AH0 S\n"
  "push P UH1 SH\n"
  "quality K W AA1 L AH0 T IY0\n"
  "quebec K W AH0 B EH1 K\n"
  "r AA1 R\n"
  "radio R EY1 D IY0 OW2\n"
  "reaction R IY0 AE1 K SH AH0 N\n"
  "reality R IY2 AE1 L AH0 T IY2\n"
  "realize R IY1 AH0 L AY2 Z\n"
  "reason R IY1 Z AH0 N\n"
  "reasons R IY1 Z AH0 N Z\n"
  "receive R AH0 S IY1 V\n"
  "receiving R AH0 S IY1 V IH0 NG\n"
  "recent R IY1 S AH0 N T\n"
  "recently R IY1 S AH0 N T L IY0\n"
  "record R AH0 K AO1 R D\n"
  "records R AH0 K AO1 R D Z\n"
  "reference R EH1 F ER0 AH0 N S\n"
  "region R IY1 JH AH0 N\n"
  "regional R IY1 JH AH0 N AH0 L\n"
  "regular R EH1 G Y AH0 L ER0\n"
  "release R IY0 L IY1 S\n"
  "released R IY0 L IY1 S T\n"
  "religion R IH0 L IH1 JH AH0 N\n"
  "religious R IH0 L IH1 JH AH0 S\n"
  "repeat R IH0 P IY1 T\n"
  "repeater R IH0 P IY1 T ER0\n"
  "republican R IH0 P AH1 B L IH0 K AH0 N\n"
  "research R IY0 S ER1 CH\n"
  "resources R IY1 S AO0 R S IH0 Z\n"
  "respect R IH0 S P EH1 K T\n"
  "response R IH0 S P AA1 N S\n"
  "responsibility R IY0 S P AA2 N S AH0 B IH1 L AH0 T IY0\n"
  "responsible R IY0 S P AA1 N S AH0 B AH0 L\n"
  "richard R IH1 CH ER0 D\n"
  "river R IH1 V ER0\n"
  "roger R AA1 JH ER0\n"
  "roll R OW1 L\n"
  "romeo R OW1 M IY0 OW2\n"
  "russia R AH1 SH AH0\n"
  "russian R AH1 SH AH0 N\n"
  "s EH1 S\n"
  "safety S EY1 F T IY0\n"
  "saturday S AE1 T ER0 D IY0\n"
  "say S EY1\n"
  "says S EH1 Z\n"
  "scan S K AE1 N\n"
  "science S AY1 AH0 N S\n"
  "search S ER1 CH\n"
  "second S EH1 K AH0 N D\n"
  "seconds S EH1 K AH0 N D Z\n"
  "secret S IY1 K R AH0 T\n"
  "secretary S EH1 K R AH0 T EH2 R IY0\n"
  "security S IH0 K Y UH1 R AH0 T IY0\n"
  "see S IY1\n"
  "senate S EH1 N AH0 T\n"
  "senior S IY1 N Y ER0\n"
  "separate S EH1 P ER0 EY2 T\n"
  "series S IH1 R IY0 Z\n"
  "serious S IH1 R IY0 AH0 S\n"
  "seriously S IH1 R IY0 AH0 S L IY0\n"
  "seven S EH1 V AH0 N\n"
  "seventeen S EH1 V AH0 N T IY1 N\n"
  "seventy S EH1 V AH0 N T IY0\n"
  "sexual S EH1 K SH UW0 AH0 L\n"
  "shall SH AE1 L\n"
  "sierra S IY0 EH1 R AH0\n"
  "signal S IH1 G N AH0 L\n"
  "significant S AH0 G N IH1 F IH0 K AH0 N T\n"
  "similar S IH1 M AH0 L ER0\n"
  "simplex S IH1 M P L EH2 K S\n"
  "six S IH1 K S\n"
  "sixteen S IH0 K S T IY1 N\n"
  "sixty S IH1 K S T IY0\n"
  "society S AH0 S AY1 AH0 T IY0\n"
  "software S AO1 F T W EH2 R\n"
  "solid S AA1 L AH0 D\n"
  "solution S AH0 L UW1 SH AH0 N\n"
  "someone S AH1 M W AH2 N\n"
  "sometimes S AH0 M T AY1 M Z\n"
  "sorry S AA1 R IY0\n"
  "sotto S AA1 T OW0\n"
  "soul S OW1 L\n"
  "sources S AO1 R S AH0 Z\n"
  "southern S AH1 DH ER0 N\n"
  "species S P IY1 SH IY0 Z\n"
  "specific S P AH0 S IH1 F IH0 K\n"
  "spirit S P IH1 R AH0 T\n"
  "square S K W EH1 R\n"
  "squelch S K W EH1 L CH\n"
  "st S T R IY1 T\n"
  "stand S T AE1 N D\n"
  "standard S T AE1 N D ER0 D\n"
  "standards S T AE1 N D ER0 D Z\n"
  "standby S T AE1 N D B AY1\n"
  "statement S T EY1 T M AH0 N T\n"
  "station S T EY1 SH AH0 N\n"
  "stories S T AO1 R IY0 Z\n"
  "strategy S T R AE1 T AH0 JH IY0\n"
  "stroke S T R OW1 K\n"
  "student S T UW1 D AH0 N T\n"
  "students S T UW1 D AH0 N T S\n"
  "studies S T AH1 D IY0 Z\n"
  "style S T AY1 L\n"
  "subject S AH0 B JH EH1 K T\n"
  "success S AH0 K S EH1 S\n"
  "successful S AH0 K S EH1 S F AH0 L\n"
  "suggest S AH0 JH EH1 S T\n"
  "supply S AH0 P L AY1\n"
  "support S AH0 P AO1 R T\n"
  "supporting S AH0 P AO1 R T IH0 NG\n"
  "supposed S AH0 P OW1 Z D\n"
  "sure SH UH1 R\n"
  "surface S ER1 F AH0 S\n"
  "surprise S ER0 P R AY1 Z\n"
  "system S IH1 S T AH0 M\n"
  "systems S IH1 S T AH0 M Z\n"
  "t T IY1\n"
  "taken T EY1 K AH0 N\n"
  "tango T AE1 NG G OW0\n"
  "target T AA1 R G AH0 T\n"
  "taste T EY1 S T\n"
  "technology T EH0 K N AA1 L AH0 JH IY0\n"
  "tee T IY1\n"
  "television T EH1 L AH0 V IH2 ZH AH0 N\n"
  "ten T EH1 N\n"
  "terrible T EH1 R AH0 B AH0 L\n"
  "test T EH1 S T\n"
  "testing T EH1 S T IH0 NG\n"
  "texas T EH1 K S AH0 S\n"
  "themselves DH EH0 M S EH1 L V Z\n"
  "theory TH IH1 R IY0\n"
  "thirteen TH ER1 T IY1 N\n"
  "thirty TH ER1 D IY2\n"
  "thomas T AA1 M AH0 S\n"
  "thousand TH AW1 Z AH0 N D\n"
  "thousands TH AW1 Z AH0 N D Z\n"
  "three TH R IY1\n"
  "time T AY1 M\n"
  "tired T AY1 ER0 D\n"
  "title T AY1 T AH0 L\n"
  "today T AH0 D EY1\n"
  "together T AH0 G EH1 DH ER0\n"
  "tomorrow T AH0 M AA1 R OW2\n"
  "tone T OW1 N\n"
  "tonight T AH0 N AY1 T\n"
  "total T OW1 T AH0 L\n"
  "totally T OW1 T AH0 L IY0\n"
  "touch T AH1 CH\n"
  "tour T UH1 R\n"
  "toward T AH0 W AO1 R D\n"
  "towards T AH0 W AO1 R D Z\n"
  "town T AW1 N\n"
  "traditional T R AH0 D IH1 SH AH0 N AH0 L\n"
  "transmit T R AE0 N Z M IH1 T\n"
  "transmitting T R AE0 N S M IH1 T IH0 NG\n"
  "travel T R AE1 V AH0 L\n"
  "treatment T R IY1 T M AH0 N T\n"
  "trial T R AY1 AH0 L\n"
  "truly T R UW1 L IY0\n"
  "truth T R UW1 TH\n"
  "tv T IY1 V IY1\n"
  "twelve T W EH1 L V\n"
  "twenty T W EH1 N T IY0\n"
  "two T UW1\n"
  "type T AY1 P\n"
  "types T AY1 P S\n"
  "uk Y UW2 K EY1\n"
  "under AH1 N D ER0\n"
  "understand AH2 N D ER0 S T AE1 N D\n"
  "understanding AH2 N D ER0 S T AE1 N D IH0 NG\n"
  "uniform Y UW1 N AH0 F AO2 R M\n"
  "union Y UW1 N Y AH0 N\n"
  "university Y UW2 N AH0 V ER1 S AH0 T IY0\n"
  "upon AH0 P AA1 N\n"
  "usa Y UW2 EH2 S EY1\n"
  "useful Y UW1 S F AH0 L\n"
  "usually Y UW1 ZH AH0 W AH0 L IY0\n"
  "v V IY1\n"
  "valley V AE1 L IY0\n"
  "value V AE1 L Y UW0\n"
  "variety V ER0 AY1 AH0 T IY0\n"
  "various V EH1 R IY0 AH0 S\n"
  "vee V IY1\n"
  "vehicle V IY1 HH IH0 K AH0 L\n"
  "version V ER1 ZH AH0 N\n"
  "very V EH1 R IY0\n"
  "via V AY1 AH0\n"
  "victor V IH1 K T ER0\n"
  "victory V IH1 K T ER0 IY0\n"
  "videos V IH1 D IY0 OW0 Z\n"
  "violence V AY1 AH0 L AH0 N S\n"
  "visit V IH1 Z IH0 T\n"
  "volume V AA1 L Y UW0 M\n"
  "vs V IY1 EH1 S\n"
  "w D AH1 B AH0 L Y UW0\n"
  "wanna W AA1 N AH0\n"
  "want W AA1 N T\n"
  "wanted W AO1 N T IH0 D\n"
  "wants W AA1 N T S\n"
  "warning W AO1 R N IH0 NG\n"
  "waste W EY1 S T\n"
  "water W AO1 T ER0\n"
  "watts W AA1 T S\n"
  "ways W EY1 Z\n"
  "weapons W EH1 P AH0 N Z\n"
  "wear W EH1 R\n"
  "wearing W EH1 R IH0 NG\n"
  "weather W EH1 DH ER0\n"
  "weird W IH1 R D\n"
  "what W AH1 T\n"
  "whatever W AH2 T EH1 V ER0\n"
  "whiskey W IH1 S K IY0\n"
  "why W AY1\n"
  "william W IH1 L Y AH0 M\n"
  "window W IH1 N D OW0\n"
  "windows W IH1 N D OW0 Z\n"
  "woman W UH1 M AH0 N\n"
  "women W IH1 M AH0 N\n"
  "wonderful W AH1 N D ER0 F AH0 L\n"
  "wow W AW1\n"
  "written R IH1 T AH0 N\n"
  "x EH1 K S\n"
  "xray EH1 K S R EY2\n"
  "y W AY1\n"
  "yankee Y AE1 NG K IY0\n"
  "yeah Y AE1\n"
  "year Y IH1 R\n"
  "years Y IH1 R Z\n"
  "you Y UW1\n"
  "your Y AO1 R\n"
  "yours Y UH1 R Z\n"
  "yourself Y ER0 S EH1 L F\n"
  "zee Z IY1\n"
  "zero Z IH1 R OW0\n"
  "zulu Z UW1 L UW2\n";

const char sotto_tts_stts_lexicon[] =
  "; Neural-voice lexicon (SottoTTS front end, tts/stts_frontend.py), written by\n"
  "; tools/tts_lexicon.py --stts.\n"
  "; sotto-tts lexicon, written by tools/tts_lexicon.py. Pronunciations from the CMU\n"
  "; Pronouncing Dictionary, Copyright (C) 1993-2015 Carnegie Mellon University, used\n"
  "; under its BSD-style licence (redistribution with this notice permitted).\n"
  "a AH0\n"
  "aaa T R IH2 P AH0 L EY1\n"
  "aaron EH1 R AH0 N\n"
  "aba EY2 B IY2 EY1\n"
  "abandon AH0 B AE1 N D AH0 N\n"
  "abandoned AH0 B AE1 N D AH0 N D\n"
  "abandoning AH0 B AE1 N D AH0 N IH0 NG\n"
  "abandonment AH0 B AE1 N D AH0 N M AH0 N T\n"
  "abbas AH0 B AA1 S\n"
  "abbot AE1 B AH0 T\n"
  "abbott AE1 B AH0 T\n"
  "abc EY1 B IY2 S IY2\n"
  "abdomen AE0 B D OW1 M AH0 N\n"
  "abdominal AE0 B D AA1 M AH0 N AH0 L\n"
  "abduction AE0 B D AH1 K SH AH0 N\n"
  "abdul AE0 B D UW1 L\n"
  "abdullah AE2 B D AH1 L AH0\n"
  "abel EY1 B AH0 L\n"
  "aberdeen AE1 B ER0 D IY2 N\n"
  "abide AH0 B AY1 D\n"
  "abiding AH0 B AY1 D IH0 NG\n"
  "abigail AE1 B AH0 G EY2 L\n"
  "abilities AH0 B IH1 L AH0 T IY2 Z\n"
  "ability AH0 B IH1 L AH0 T IY2\n"
  "able EY1 B AH0 L\n"
  "abnormalities AE2 B N AO0 R M AE1 L AH0 T IY0 Z\n"
  "aboard AH0 B AO1 R D\n"
  "abolish AH0 B AA1 L IH0 SH\n"
  "abolished AH0 B AA1 L IH0 SH T\n"
  "abolition AE2 B AH0 L IH1 SH AH0 N\n"
  "aboriginal AE2 B ER0 IH1 JH AH0 N AH0 L\n"
  "abort AH0 B AO1 R T\n"
  "abortion AH0 B AO1 R SH AH0 N\n"
  "abortions AH0 B AO1 R SH AH0 N Z\n"
  "abound AH0 B AW1 N D\n"
  "about AH0 B AW1 T\n"
  "above AH0 B AH1 V\n"
  "abraham EY1 B R AH0 HH AE2 M\n"
  "abrams EY1 B R AH0 M Z\n"
  "abroad AH0 B R AO1 D\n"
  "abrupt AH0 B R AH1 P T\n"
  "abruptly AH0 B R AH1 P T L IY0\n"
  "absence AE1 B S AH0 N S\n"
  "absent AE1 B S AH0 N T\n"
  "absolute AE1 B S AH0 L UW2 T\n"
  "absolutely AE2 B S AH0 L UW1 T L IY0\n"
  "absorb AH0 B Z AO1 R B\n"
  "absorbed AH0 B Z AO1 R B D\n"
  "absorbing AH0 B Z AO1 R B IH0 NG\n"
  "absorption AH0 B Z AO1 R P SH AH0 N\n"
  "absurd AH0 B S ER1 D\n"
  "abu AE1 B UW0\n"
  "abundance AH0 B AH1 N D AH0 N S\n"
  "abundant AH0 B AH1 N D AH0 N T\n"
  "abuse AH0 B Y UW1 S\n"
  "abused AH0 B Y UW1 Z D\n"
  "abusers AH0 B Y UW1 Z ER0 Z\n"
  "abuses AH0 B Y UW1 S IH0 Z\n"
  "abusing AH0 B Y UW1 Z IH0 NG\n"
  "abusive AH0 B Y UW1 S IH0 V\n"
  "abyss AH0 B IH1 S\n"
  "ac EY1 S IY1\n"
  "aca AE1 K AH0\n"
  "academia AE2 K AH0 D IY1 M IY0 AH0\n"
  "academic AE2 K AH0 D EH1 M IH0 K\n"
  "academics AE2 K AH0 D EH1 M IH0 K S\n"
  "academies AH0 K AE1 D AH0 M IY0 Z\n"
  "academy AH0 K AE1 D AH0 M IY0\n"
  "acc AY2 S IY2 S IY1\n"
  "acceleration AE2 K S EH2 L ER0 EY1 SH AH0 N\n"
  "accelerator AE0 K S EH1 L ER0 EY2 T ER0\n"
  "acceptance AE0 K S EH1 P T AH0 N S\n"
  "accessibility AE2 K S EH0 S AH0 B IH1 L IH0 T IY0\n"
  "accessible AE0 K S EH1 S AH0 B AH0 L\n"
  "accession AH0 K S EH1 SH AH0 N\n"
  "accessories AE0 K S EH1 S ER0 IY0 Z\n"
  "accessory AE0 K S EH1 S ER0 IY0\n"
  "accident AE1 K S AH0 D AH0 N T\n"
  "accidental AE2 K S AH0 D EH1 N T AH0 L\n"
  "accidentally AE2 K S AH0 D EH1 N T AH0 L IY0\n"
  "accidents AE1 K S AH0 D AH0 N T S\n"
  "acclaim AH0 K L EY1 M\n"
  "acclaimed AH0 K L EY1 M D\n"
  "accommodate AH0 K AA1 M AH0 D EY2 T\n"
  "accommodating AH0 K AA1 M AH0 D EY2 T IH0 NG\n"
  "accommodation AH0 K AA2 M AH0 D EY1 SH AH0 N\n"
  "accommodations AH0 K AA2 M AH0 D EY1 SH AH0 N Z\n"
  "accompanied AH0 K AH1 M P AH0 N IY0 D\n"
  "accompany AH0 K AH1 M P AH0 N IY0\n"
  "accompanying AH0 K AH1 M P AH0 N IY0 IH0 NG\n"
  "accomplish AH0 K AA1 M P L IH0 SH\n"
  "accomplished AH0 K AA1 M P L IH0 SH T\n"
  "accomplishment AH0 K AA1 M P L IH0 SH M AH0 N T\n"
  "accomplishments AH0 K AA1 M P L IH0 SH M AH0 N T S\n"
  "accord AH0 K AO1 R D\n"
  "accordance AH0 K AO1 R D AH0 N S\n"
  "according AH0 K AO1 R D IH0 NG\n"
  "accordingly AH0 K AO1 R D IH0 NG L IY0\n"
  "account AH0 K AW1 N T\n"
  "accountability AH0 K AW1 N T AH0 B IH2 L IH0 T IY0\n"
  "accountable AH0 K AW1 N T AH0 B AH0 L\n"
  "accountant AH0 K AW1 N T AH0 N T\n"
  "accountants AH0 K AW1 N T AH0 N T S\n"
  "accounted AH0 K AW1 N T IH0 D\n"
  "accounting AH0 K AW1 N T IH0 NG\n"
  "accounts AH0 K AW1 N T S\n"
  "accreditation AH0 K R EH2 D AH0 T EY1 SH AH0 N\n"
  "accredited AH0 K R EH1 D IH0 T IH0 D\n"
  "accumulate AH0 K Y UW1 M Y AH0 L EY2 T\n"
  "accumulated AH0 K Y UW1 M Y AH0 L EY2 T IH0 D\n"
  "accumulation AH0 K Y UW2 M Y AH0 L EY1 SH AH0 N\n"
  "accuracy AE1 K Y ER0 AH0 S IY0\n"
  "accurate AE1 K Y ER0 AH0 T\n"
  "accurately AE1 K Y ER0 AH0 T L IY0\n"
  "accusation AE2 K Y AH0 Z EY1 SH AH0 N\n"
  "accusations AE2 K Y AH0 Z EY1 SH AH0 N Z\n"
  "accuse AH0 K Y UW1 Z\n"
  "accused AH0 K Y UW1 Z D\n"
  "accuses AH0 K Y UW1 Z IH0 Z\n"
  "accusing AH0 K Y UW1 Z IH0 NG\n"
  "accustomed AH0 K AH1 S T AH0 M D\n"
  "ache EY1 K\n"
  "aches EY1 K S\n"
  "achieve AH0 CH IY1 V\n"
  "achieved AH0 CH IY1 V D\n"
  "achievement AH0 CH IY1 V M AH0 N T\n"
  "achievements AH0 CH IY1 V M AH0 N T S\n"
  "achieves AH0 CH IY1 V Z\n"
  "achieving AH0 CH IY1 V IH0 NG\n"
  "achilles AH0 K IH1 L IY0 Z\n"
  "aching EY1 K IH0 NG\n"
  "acid AE1 S AH0 D\n"
  "acidic AH0 S IH1 D IH0 K\n"
  "acids AE1 S AH0 D Z\n"
  "acknowledge AE0 K N AA1 L IH0 JH\n"
  "acknowledged AE0 K N AA1 L IH0 JH D\n"
  "acknowledgement AE0 K N AA1 L IH0 JH M AH0 N T\n"
  "acknowledges AE0 K N AA1 L IH0 JH IH0 Z\n"
  "acknowledging AE0 K N AA1 L IH0 JH IH0 NG\n"
  "acne AE1 K N IY0\n"
  "acoustic AH0 K UW1 S T IH0 K\n"
  "acquaintance AH0 K W EY1 N T AH0 N S\n"
  "acquaintances AH0 K W EY1 N T AH0 N S IH0 Z\n"
  "acquainted AH0 K W EY1 N T IH0 D\n"
  "acquire AH0 K W AY1 ER0\n"
  "acquired AH0 K W AY1 ER0 D\n"
  "acquires AH0 K W AY1 ER0 Z\n"
  "acquiring AH0 K W AY1 R IH0 NG\n"
  "acquisition AE2 K W AH0 Z IH1 SH AH0 N\n"
  "acquisitions AE2 K W AH0 Z IH1 SH AH0 N Z\n"
  "acquitted AH0 K W IH1 T IH0 D\n"
  "acre EY1 K ER0\n"
  "acres EY1 K ER0 Z\n"
  "acronym AE1 K R AH0 N IH0 M\n"
  "across AH0 K R AO1 S\n"
  "acrylic AH0 K R IH1 L IH0 K\n"
  "action AE1 K SH AH0 N\n"
  "actions AE1 K SH AH0 N Z\n"
  "activate AE1 K T AH0 V EY2 T\n"
  "activated AE1 K T AH0 V EY2 T IH0 D\n"
  "activating AE1 K T AH0 V EY2 T IH0 NG\n"
  "activation AE2 K T AH0 V EY1 SH AH0 N\n"
  "activism AE1 K T IH0 V IH2 Z AH0 M\n"
  "activities AE0 K T IH1 V AH0 T IY0 Z\n"
  "actor AE1 K T ER0\n"
  "actors AE1 K T ER0 Z\n"
  "actress AE1 K T R AH0 S\n"
  "actresses AE1 K T R AH0 S IH0 Z\n"
  "actual AE1 K CH AH0 W AH0 L\n"
  "acute AH0 K Y UW1 T\n"
  "ada EY1 D AH0\n"
  "adam AE1 D AH0 M\n"
  "adamant AE1 D AH0 M AH0 N T\n"
  "adams AE1 D AH0 M Z\n"
  "adapt AH0 D AE1 P T\n"
  "adaptation AE2 D AH0 P T EY1 SH AH0 N\n"
  "adapted AH0 D AE1 P T IH0 D\n"
  "adapter AH0 D AE1 P T ER0\n"
  "adapting AH0 D AE1 P T IH0 NG\n"
  "adaptive AH0 D AE1 P T IH0 V\n"
  "added AE1 D AH0 D\n"
  "addicted AH0 D IH1 K T IH0 D\n"
  "addiction AH0 D IH1 K SH AH0 N\n"
  "addictive AH0 D IH1 K T IH0 V\n"
  "addison AE1 D AH0 S AH0 N\n"
  "addition AH0 D IH1 SH AH0 N\n"
  "additional AH0 D IH1 SH AH0 N AH0 L\n"
  "additionally AH0 D IH1 SH AH0 N AH2 L IY0\n"
  "additions AH0 D IH1 SH AH0 N Z\n"
  "addressed AH0 D R EH1 S T\n"
  "addressing AH0 D R EH1 S IH0 NG\n"
  "adelaide AE1 D AH0 L EY2 D\n"
  "adele AH0 D EH1 L\n"
  "adept AH0 D EH1 P T\n"
  "adequate AE1 D AH0 K W AH0 T\n"
  "adequately AE1 D AH0 K W AH0 T L IY0\n"
  "adhd EY2 D IY2 EY2 CH D IY1\n"
  "adhere AH0 D HH IH1 R\n"
  "adherence AH0 D HH IH1 R AH0 N S\n"
  "adhesive AE0 D HH IY1 S IH0 V\n"
  "adidas AH0 D IY1 D AH0 S\n"
  "adjacent AH0 JH EY1 S AH0 N T\n"
  "adjective AE1 JH IH0 K T IH0 V\n"
  "adjoining AH0 JH OY1 N IH0 NG\n"
  "adjourned AH0 JH ER1 N D\n"
  "adjunct AE1 JH AH2 NG K T\n"
  "adjust AH0 JH AH1 S T\n"
  "adjustable AH0 JH AH1 S T AH0 B AH0 L\n"
  "adjusted AH0 JH AH1 S T IH0 D\n"
  "adjusting AH0 JH AH1 S T IH0 NG\n"
  "adjustment AH0 JH AH1 S T M AH0 N T\n"
  "adjustments AH0 JH AH1 S T M AH0 N T S\n"
  "adler AE1 D L ER0\n"
  "administer AH0 D M IH1 N AH0 S T ER0\n"
  "administered AH0 D M IH1 N AH0 S T ER0 D\n"
  "administering AE0 D M IH1 N IH0 S T ER2 IH0 NG\n"
  "administrative AH0 D M IH1 N AH0 S T R EY2 T IH0 V\n"
  "administrator AH0 D M IH1 N AH0 S T R EY2 T ER0\n"
  "administrators AE0 D M IH1 N IH0 S T R EY2 T ER0 Z\n"
  "admirable AE1 D M ER0 AH0 B AH0 L\n"
  "admiral AE1 D M ER0 AH0 L\n"
  "admiralty AE1 D M ER0 AH0 L T IY0\n"
  "admiration AE2 D M ER0 EY1 SH AH0 N\n"
  "admired AH0 D M AY1 ER0 D\n"
  "admit AH0 D M IH1 T\n"
  "admits AH0 D M IH1 T S\n"
  "admitted AH0 D M IH1 T IH0 D\n"
  "admittedly AE0 D M IH1 T IH0 D L IY0\n"
  "adobe AH0 D OW1 B IY0\n"
  "adolescence AE2 D AH0 L EH1 S AH0 N S\n"
  "adolescent AE2 D AH0 L EH1 S AH0 N T\n"
  "adolescents AE2 D AH0 L EH1 S AH0 N T S\n"
  "adolf EY1 D AA0 L F\n"
  "adopt AH0 D AA1 P T\n"
  "adopted AH0 D AA1 P T IH0 D\n"
  "adopting AH0 D AA1 P T IH0 NG\n"
  "adoption AH0 D AA1 P SH AH0 N\n"
  "adopts AH0 D AA1 P T S\n"
  "adorable AH0 D AO1 R AH0 B AH0 L\n"
  "adore AH0 D AO1 R\n"
  "adored AH0 D AO1 R D\n"
  "adorned AH0 D AO1 R N D\n"
  "adrenaline AH0 D R EH1 N AH0 L AH0 N\n"
  "adrian EY1 D R IY0 AH0 N\n"
  "adult AH0 D AH1 L T\n"
  "adultery AH0 D AH1 L T ER0 IY0\n"
  "adulthood AH0 D AH1 L T HH UH2 D\n"
  "adults AH0 D AH1 L T S\n"
  "advance AH0 D V AE1 N S\n"
  "advanced AH0 D V AE1 N S T\n"
  "advancement AH0 D V AE1 N S M AH0 N T\n"
  "advances AH0 D V AE1 N S AH0 Z\n"
  "advancing AH0 D V AE1 N S IH0 NG\n"
  "advantageous AE2 D V AH0 N T EY1 JH AH0 S\n"
  "adversary AE1 D V ER0 S EH2 R IY0\n"
  "advert AE1 D V ER0 T\n"
  "advertise AE1 D V ER0 T AY2 Z\n"
  "advertised AE1 D V ER0 T AY2 Z D\n"
  "advertisement AE0 D V ER1 T AH0 Z M AH0 N T\n"
  "advertisements AE1 D V ER0 T AY2 Z M AH0 N T S\n"
  "advertiser AE1 D V ER0 T AY2 Z ER0\n"
  "advertisers AE1 D V ER0 T AY2 Z ER0 Z\n"
  "advertising AE1 D V ER0 T AY2 Z IH0 NG\n"
  "advice AE0 D V AY1 S\n"
  "advisable AH0 D V AY1 Z AH0 B AH0 L\n"
  "advised AE0 D V AY1 Z D\n"
  "advisers AE0 D V AY1 Z ER0 Z\n"
  "advisor AE0 D V AY1 Z ER0\n"
  "advisors AE0 D V AY1 Z ER0 Z\n"
  "advisory AE0 D V AY1 Z ER0 IY0\n"
  "advocacy AE1 D V AH0 K AH0 S IY0\n"
  "advocate AE1 D V AH0 K AH0 T\n"
  "advocated AE1 D V AH0 K EY2 T IH0 D\n"
  "advocates AE1 D V AH0 K AH0 T S\n"
  "advocating AE1 D V AH0 K EY2 T IH0 NG\n"
  "ae EY1\n"
  "aerial EH1 R IY0 AH0 L\n"
  "aero EH1 R OW0\n"
  "aerospace EH1 R OW0 S P EY2 S\n"
  "aesthetic EH0 S TH EH1 T IH0 K\n"
  "aesthetics EH0 S TH EH1 T IH0 K S\n"
  "afar AH0 F AA1 R\n"
  "affair AH0 F EH1 R\n"
  "affairs AH0 F EH1 R Z\n"
  "affect AH0 F EH1 K T\n"
  "affected AH0 F EH1 K T IH0 D\n"
  "affecting AH0 F EH1 K T IH0 NG\n"
  "affection AH0 F EH1 K SH AH0 N\n"
  "affectionate AH0 F EH1 K SH AH0 N AH0 T\n"
  "affects AH0 F EH1 K T S\n"
  "affidavit AE2 F AH0 D EY1 V AH0 T\n"
  "affiliate AH0 F IH1 L IY0 EY2 T\n"
  "affiliated AH0 F IH1 L IY0 EY2 T IH0 D\n"
  "affiliates AH0 F IH1 L IY0 AH0 T S\n"
  "affiliation AH0 F IH2 L IY0 EY1 SH AH0 N\n"
  "affinity AH0 F IH1 N AH0 T IY0\n"
  "affirmative AH0 F ER1 M AH0 T IH0 V\n"
  "affirmed AH0 F ER1 M D\n"
  "afflicted AH0 F L IH1 K T IH0 D\n"
  "affluent AE1 F L UW0 AH0 N T\n"
  "afford AH0 F AO1 R D\n"
  "affordable AH0 F AO1 R D AH0 B AH0 L\n"
  "afforded AH0 F AO1 R D AH0 D\n"
  "afghan AE1 F G AE2 N\n"
  "afghanistan AE0 F G AE1 N AH0 S T AE2 N\n"
  "afl EY2 EH2 F EH1 L\n"
  "afloat AH0 F L OW1 T\n"
  "aforementioned AH0 F AO1 R M EH2 N SH AH0 N D\n"
  "afraid AH0 F R EY1 D\n"
  "africa AE1 F R AH0 K AA0\n"
  "african AE1 F R AH0 K AH0 N\n"
  "africans AE1 F R AH0 K AH0 N Z\n"
  "after AE1 F T ER0\n"
  "afterlife AE1 F T ER0 L AY2 F\n"
  "aftermath AE1 F T ER0 M AE2 TH\n"
  "afternoon AE2 F T ER0 N UW1 N\n"
  "afternoons AE2 F T ER0 N UW1 N Z\n"
  "afterward AE1 F T ER0 W ER0 D\n"
  "afterwards AE1 F T ER0 W ER0 D Z\n"
  "again AH0 G EH1 N\n"
  "agencies EY1 JH AH0 N S IY0 Z\n"
  "agency EY1 JH AH0 N S IY0\n"
  "agenda AH0 JH EH1 N D AH0\n"
  "agendas AH0 JH EH1 N D AH0 Z\n"
  "agent EY1 JH AH0 N T\n"
  "agents EY1 JH AH0 N T S\n"
  "aggravated AE1 G R AH0 V EY2 T IH0 D\n"
  "aggregate AE1 G R AH0 G AH0 T\n"
  "aggregation AE2 G R AH0 G EY1 SH AH0 N\n"
  "aggression AH0 G R EH1 SH AH0 N\n"
  "aggressive AH0 G R EH1 S IH0 V\n"
  "aggressively AH0 G R EH1 S IH0 V L IY0\n"
  "agile AE1 JH AH0 L\n"
  "agility AH0 JH IH1 L AH0 T IY0\n"
  "agitated AE1 JH AH0 T EY2 T IH0 D\n"
  "agnes AE1 G N IH0 S\n"
  "ago AH0 G OW1\n"
  "agony AE1 G AH0 N IY0\n"
  "agree AH0 G R IY1\n"
  "agreed AH0 G R IY1 D\n"
  "agreeing AH0 G R IY1 IH0 NG\n"
  "agreement AH0 G R IY1 M AH0 N T\n"
  "agreements AH0 G R IY1 M AH0 N T S\n"
  "agrees AH0 G R IY1 Z\n"
  "agricultural AE2 G R AH0 K AH1 L CH ER0 AH0 L\n"
  "agriculture AE1 G R IH0 K AH2 L CH ER0\n"
  "ah AA1\n"
  "aha AA2 HH AA1\n"
  "ahead AH0 HH EH1 D\n"
  "ahh AA1\n"
  "ahmad AA1 M AA0 D\n"
  "ahmed AA1 M AH0 D\n"
  "ai AY1\n"
  "aidan EY1 D AA0 N\n"
  "airbus EH1 R B AH0 S\n"
  "aires EH1 R IY0 Z\n"
  "airline EH1 R L AY2 N\n"
  "airlines EH1 R L AY2 N Z\n"
  "airways EH1 R W EY2 Z\n"
  "aisle AY1 L\n"
  "aitch EY1 CH\n"
  "ajax EY1 JH AE2 K S\n"
  "aka AA1 K AH0\n"
  "akbar AE1 K B ER0\n"
  "akin AH0 K IH1 N\n"
  "akron AE1 K R AH0 N\n"
  "ala AE1 L AH0\n"
  "alabama AE2 L AH0 B AE1 M AH0\n"
  "alan AE1 L AH0 N\n"
  "alaska AH0 L AE1 S K AH0\n"
  "alba AE1 L B AH0\n"
  "albania AE0 L B EY1 N IY0 AH0\n"
  "albanian AE0 L B EY1 N IY0 AH0 N\n"
  "albany AO1 L B AH0 N IY0\n"
  "albeit AO0 L B IY1 IH0 T\n"
  "albert AE1 L B ER0 T\n"
  "alberta AE0 L B ER1 T AH0\n"
  "alberto AE0 L B ER1 T OW0\n"
  "albion AE1 L B IY0 AH0 N\n"
  "album AE1 L B AH0 M\n"
  "albums AE1 L B AH0 M Z\n"
  "albuquerque AE1 L B AH0 K ER0 K IY0\n"
  "alcohol AE1 L K AH0 HH AA2 L\n"
  "alcoholic AE2 L K AH0 HH AA1 L IH0 K\n"
  "alcoholism AE1 L K AH0 HH AO2 L IH2 Z AH0 M\n"
  "ale EY1 L\n"
  "alec AE1 L IH0 K\n"
  "alejandro AA0 L EY0 Y AA1 N D R OW0\n"
  "alert AH0 L ER1 T\n"
  "alex AE1 L AH0 K S\n"
  "alexa AH0 L EH1 K S AH0\n"
  "alexander AE2 L AH0 G Z AE1 N D ER0\n"
  "alexandra AE2 L EH0 G Z AE1 N D R AH0\n"
  "alexandria AE2 L AH0 G Z AE1 N D R IY0 AH0\n"
  "alfa AE1 L F AH0\n"
  "alfred AE1 L F R AH0 D\n"
  "alfredo AE2 L F R EY1 D OW0\n"
  "algae AE1 L JH IY0\n"
  "algebra AE1 L JH AH0 B R AH0\n"
  "algeria AE0 L JH IH1 R IY0 AH0\n"
  "algerian AE0 L JH IH1 R IY0 AH0 N\n"
  "algorithm AE1 L G ER0 IH2 DH AH0 M\n"
  "algorithms AE1 L G ER0 IH2 DH AH0 M Z\n"
  "ali AA1 L IY0\n"
  "alias EY1 L IY0 AH0 S\n"
  "alice AE1 L AH0 S\n"
  "alicia AH0 L IH1 SH AH0\n"
  "alien EY1 L IY0 AH0 N\n"
  "alienated EY1 L IY0 AH0 N EY2 T IH0 D\n"
  "aliens EY1 L IY0 AH0 N Z\n"
  "alignment AH0 L AY1 N M AH0 N T\n"
  "alike AH0 L AY1 K\n"
  "alison AE1 L IH0 S AH0 N\n"
  "alistair AE1 L IH0 S T EH2 R\n"
  "alive AH0 L AY1 V\n"
  "alkaline AE1 L K AH0 L AY2 N\n"
  "allah AA1 L AH0\n"
  "allan AE1 L AH0 N\n"
  "allegation AE2 L AH0 G EY1 SH AH0 N\n"
  "allegations AE2 L AH0 G EY1 SH AH0 N Z\n"
  "alleged AH0 L EH1 JH D\n"
  "allegedly AH0 L EH1 JH AH0 D L IY0\n"
  "alleges AH0 L EH1 JH AH0 Z\n"
  "allegiance AH0 L IY1 JH AH0 N S\n"
  "alleging AH0 L EH1 JH IH0 NG\n"
  "allen AE1 L AH0 N\n"
  "allergic AH0 L ER1 JH IH0 K\n"
  "allergies AE1 L ER0 JH IY0 Z\n"
  "allergy AE1 L ER0 JH IY0\n"
  "alleviate AH0 L IY1 V IY0 EY2 T\n"
  "alley AE1 L IY0\n"
  "alliance AH0 L AY1 AH0 N S\n"
  "alliances AH0 L AY1 AH0 N S AH0 Z\n"
  "allied AH0 L AY1 D\n"
  "allies AE1 L AY0 Z\n"
  "alligator AE1 L AH0 G EY2 T ER0\n"
  "allison AE1 L AH0 S AH0 N\n"
  "allocate AE1 L AH0 K EY2 T\n"
  "allocated AE1 L AH0 K EY2 T IH0 D\n"
  "allocation AE2 L AH0 K EY1 SH AH0 N\n"
  "allotted AH0 L AA1 T IH0 D\n"
  "allow AH0 L AW1\n"
  "allowance AH0 L AW1 AH0 N S\n"
  "allowances AH0 L AW1 AH0 N S IH0 Z\n"
  "allowed AH0 L AW1 D\n"
  "allowing AH0 L AW1 IH0 NG\n"
  "allows AH0 L AW1 Z\n"
  "alloy AE1 L OY2\n"
  "ally AE1 L AY0\n"
  "alma AA1 L M AH0\n"
  "almond AA1 M AH0 N D\n"
  "almonds AA1 L M AH0 N D Z\n"
  "alonso AH0 L AA1 N S OW0\n"
  "alpha AE1 L F AH0\n"
  "alphabet AE1 L F AH0 B EH2 T\n"
  "alpine AE1 L P AY2 N\n"
  "alps AE1 L P S\n"
  "als AE1 L Z\n"
  "alt AA1 L T\n"
  "altar AO1 L T ER0\n"
  "alter AO1 L T ER0\n"
  "alteration AO2 L T ER0 EY1 SH AH0 N\n"
  "alterations AO2 L T ER0 EY1 SH AH0 N Z\n"
  "altered AO1 L T ER0 D\n"
  "altering AO1 L T ER0 IH0 NG\n"
  "alternate AO1 L T ER0 N AH0 T\n"
  "alternating AO1 L T ER0 N EY2 T IH0 NG\n"
  "alternative AO0 L T ER1 N AH0 T IH0 V\n"
  "alternatively AO0 L T ER1 N AH0 T IH0 V L IY0\n"
  "alternatives AO0 L T ER1 N AH0 T IH0 V Z\n"
  "altitude AE1 L T AH0 T UW2 D\n"
  "alto AE1 L T OW0\n"
  "altogether AO2 L T AH0 G EH1 DH ER0\n"
  "aluminium AH0 L UW1 M IH0 N AH0 M\n"
  "aluminum AH0 L UW1 M AH0 N AH0 M\n"
  "alumni AH0 L AH1 M N AY2\n"
  "alvarez AE1 L V ER0 EH2 Z\n"
  "alvin AE1 L V IH0 N\n"
  "always AO1 L W EY2 Z\n"
  "ama EY2 EH2 M EY1\n"
  "amanda AH0 M AE1 N D AH0\n"
  "amateur AE1 M AH0 T ER2\n"
  "amateurs AE1 M AH0 T ER2 Z\n"
  "amazed AH0 M EY1 Z D\n"
  "amazing AH0 M EY1 Z IH0 NG\n"
  "amazingly AH0 M EY1 Z IH0 NG L IY0\n"
  "amazon AE1 M AH0 Z AA2 N\n"
  "ambassador AE0 M B AE1 S AH0 D ER0\n"
  "ambassadors AE0 M B AE1 S AH0 D ER0 Z\n"
  "amber AE1 M B ER0\n"
  "ambient AE1 M B IY0 AH0 N T\n"
  "ambiguity AE2 M B IH0 G Y UW1 AH0 T IY0\n"
  "ambiguous AE0 M B IH1 G Y UW0 AH0 S\n"
  "ambulance AE1 M B Y AH0 L AH0 N S\n"
  "ambush AE1 M B UH2 SH\n"
  "amc EY1 EH2 M S IY1\n"
  "amd EY1 EH2 M D IY1\n"
  "amelia AH0 M IY1 L Y AH0\n"
  "amen EY0 M EH1 N\n"
  "amend AH0 M EH1 N D\n"
  "amended AH0 M EH1 N D IH0 D\n"
  "amendment AH0 M EH1 N D M AH0 N T\n"
  "amendments AH0 M EH1 N D M AH0 N T S\n"
  "amends AH0 M EH1 N D Z\n"
  "amenities AH0 M EH1 N AH0 T IY0 Z\n"
  "america AH0 M EH1 R AH0 K AH0\n"
  "american AH0 M EH1 R AH0 K AH0 N\n"
  "americans AH0 M EH1 R AH0 K AH0 N Z\n"
  "americas AH0 M EH1 R AH0 K AH0 Z\n"
  "ami AA1 M IY0\n"
  "amid AH0 M IH1 D\n"
  "amidst AH0 M IH1 D S T\n"
  "amino AH0 M IY1 N OW0\n"
  "amir AH0 M IH1 R\n"
  "amish AA1 M IH0 SH\n"
  "ammonia AH0 M OW1 N Y AH0\n"
  "ammunition AE2 M Y AH0 N IH1 SH AH0 N\n"
  "amnesia AE0 M N IY1 ZH AH0\n"
  "amnesty AE1 M N AH0 S T IY0\n"
  "among AH0 M AH1 NG\n"
  "amongst AH0 M AH1 NG S T\n"
  "amos EY1 M AH0 S\n"
  "amount AH0 M AW1 N T\n"
  "amounted AH0 M AW1 N T IH0 D\n"
  "amounts AH0 M AW1 N T S\n"
  "ample AE1 M P AH0 L\n"
  "amplified AE1 M P L AH0 F AY2 D\n"
  "amplifier AE1 M P L AH0 F AY2 ER0\n"
  "amplitude AE1 M P L AH0 T UW2 D\n"
  "amsterdam AE1 M S T ER0 D AE2 M\n"
  "amused AH0 M Y UW1 Z D\n"
  "amusement AH0 M Y UW1 Z M AH0 N T\n"
  "amusing AH0 M Y UW1 Z IH0 NG\n"
  "ana AA1 N AH0\n"
  "anaheim AE1 N AH0 HH AY2 M\n"
  "anal EY1 N AH0 L\n"
  "analog AE1 N AH0 L AO2 G\n"
  "analogous AH0 N AE1 L AH0 G AH0 S\n"
  "analogue AE1 N AH0 L AO2 G\n"
  "analogy AH0 N AE1 L AH0 JH IY0\n"
  "analyses AH0 N AE1 L AH0 S IY2 Z\n"
  "analysis AH0 N AE1 L AH0 S AH0 S\n"
  "analyst AE1 N AH0 L IH0 S T\n"
  "analysts AE1 N AH0 L IH0 S T S\n"
  "analytic AE2 N AH0 L IH1 T IH0 K\n"
  "analytical AE2 N AH0 L IH1 T IH0 K AH0 L\n"
  "analytics AE2 N AH0 L IH1 T IH0 K S\n"
  "analyze AE1 N AH0 L AY2 Z\n"
  "analyzed AE1 N AH0 L AY2 Z D\n"
  "analyzing AE1 N AH0 L AY2 Z IH0 NG\n"
  "anarchist AE1 N ER0 K IH2 S T\n"
  "anarchy AE1 N ER0 K IY2\n"
  "anatomy AH0 N AE1 T AH0 M IY0\n"
  "anchor AE1 NG K ER0\n"
  "anchorage AE1 NG K ER0 AH0 JH\n"
  "anchored AE1 NG K ER0 D\n"
  "anchors AE1 NG K ER0 Z\n"
  "ancient EY1 N CH AH0 N T\n"
  "anders AE1 N D ER0 Z\n"
  "andersen AE1 N D ER0 S AH0 N\n"
  "anderson AE1 N D ER0 S AH0 N\n"
  "andre AA1 N D R EY2\n"
  "andreas AA0 N D R EY1 AH0 S\n"
  "andrew AE1 N D R UW0\n"
  "andrews AE1 N D R UW2 Z\n"
  "anecdotes AE1 N AH0 K D OW2 T S\n"
  "anesthesia AE2 N IH0 S TH IY1 ZH AH0\n"
  "angel EY1 N JH AH0 L\n"
  "angela AE1 N JH AH0 L AH0\n"
  "angeles AE1 N JH AH0 L IH0 S\n"
  "angelina AE0 N JH EH0 L IY1 N AH0\n"
  "angelo AE1 N JH AH0 L OW2\n"
  "angels EY1 N JH AH0 L Z\n"
  "anger AE1 NG G ER0\n"
  "angered AE1 NG G ER0 D\n"
  "angie AE1 N JH IY0\n"
  "angle AE1 NG G AH0 L\n"
  "angled AE1 NG G AH0 L D\n"
  "angles AE1 NG G AH0 L Z\n"
  "anglican AE1 NG G L AH0 K AH0 N\n"
  "anglo AE1 NG G L OW0\n"
  "angola AE0 NG G OW1 L AH0\n"
  "angrily AE1 NG G R AH0 L IY0\n"
  "angst AA1 NG K S T\n"
  "angular AE1 NG G Y AH0 L ER0\n"
  "angus AE1 NG G AH0 S\n"
  "animal AE1 N AH0 M AH0 L\n"
  "animals AE1 N AH0 M AH0 L Z\n"
  "animated AE1 N AH0 M EY2 T IH0 D\n"
  "animation AE2 N AH0 M EY1 SH AH0 N\n"
  "animations AE2 N AH0 M EY1 SH AH0 N Z\n"
  "anime AE2 N IH0 M EY1\n"
  "anita AH0 N IY1 T AH0\n"
  "ankara AE1 NG K ER0 AH0\n"
  "ankle AE1 NG K AH0 L\n"
  "ankles AE1 NG K AH0 L Z\n"
  "anna AE1 N AH0\n"
  "annals AE1 N AH0 L Z\n"
  "annexed AE1 N EH0 K S T\n"
  "anniversary AE2 N AH0 V ER1 S ER0 IY0\n"
  "annotated AE2 N AH0 T EY1 T IH0 D\n"
  "announce AH0 N AW1 N S\n"
  "announced AH0 N AW1 N S T\n"
  "announcement AH0 N AW1 N S M AH0 N T\n"
  "announcements AH0 N AW1 N S M AH0 N T S\n"
  "announcer AH0 N AW1 N S ER0\n"
  "announces AH0 N AW1 N S IH0 Z\n"
  "announcing AH0 N AW1 N S IH0 NG\n"
  "annoy AH0 N OY1\n"
  "annoyance AH0 N OY1 AH0 N S\n"
  "annoyed AH0 N OY1 D\n"
  "annoying AH0 N OY1 IH0 NG\n"
  "annoys AH0 N OY1 Z\n"
  "annual AE1 N Y UW0 AH0 L\n"
  "annually AE1 N Y UW0 AH0 L IY0\n"
  "annuity AH0 N UW1 AH0 T IY0\n"
  "anomalies AH0 N AA1 M AH0 L IY0 Z\n"
  "anomaly AH0 N AA1 M AH0 L IY0\n"
  "anon AE2 N AO1 N\n"
  "anonymous AH0 N AA1 N AH0 M AH0 S\n"
  "anonymously AH0 N AA1 N AH0 M AH0 S L IY0\n"
  "another AH0 N AH1 DH ER0\n"
  "answer AE1 N S ER0\n"
  "answered AE1 N S ER0 D\n"
  "answering AE1 N S ER0 IH0 NG\n"
  "answers AE1 N S ER0 Z\n"
  "antagonist AE0 N T AE1 G AH0 N AH0 S T\n"
  "antarctica AE2 N T AA1 R K T IH0 K AH0\n"
  "ante AE1 N T IY0\n"
  "antenna AE0 N T EH1 N AH0\n"
  "antennas AE0 N T EH1 N AH0 Z\n"
  "anterior AE0 N T IH1 R IY0 ER0\n"
  "anthem AE1 N TH AH0 M\n"
  "anthology AE0 N TH AA1 L AH0 JH IY0\n"
  "anthony AE1 N TH AH0 N IY0\n"
  "anthropology AE2 N TH R AH0 P AA1 L AH0 JH IY0\n"
  "anti AE1 N T IY2\n"
  "antibiotic AE2 N T IY0 B AY0 AA1 T IH0 K\n"
  "antibiotics AE2 N T IY0 B AY0 AA1 T IH0 K S\n"
  "antibodies AE1 N T IH0 B AA2 D IY0 Z\n"
  "anticipate AE0 N T IH1 S AH0 P EY2 T\n"
  "anticipated AE0 N T IH1 S AH0 P EY2 T IH0 D\n"
  "anticipating AE0 N T IH1 S AH0 P EY2 T IH0 NG\n"
  "anticipation AE0 N T IH2 S AH0 P EY1 SH AH0 N\n"
  "antiquities AE0 N T IH1 K W AH0 T IY0 Z\n"
  "antiquity AE0 N T IH1 K W AH0 T IY0\n"
  "antitrust AE2 N T AY0 T R AH1 S T\n"
  "antoine AA0 N T W AA1 N\n"
  "anton AE1 N T AO2 N\n"
  "antonio AE0 N T OW1 N IY2 OW0\n"
  "antony AE1 N T AH0 N IY0\n"
  "anus EY1 N AH0 S\n"
  "anxiety AE0 NG Z AY1 AH0 T IY0\n"
  "anxious AE1 NG K SH AH0 S\n"
  "anybody EH1 N IY0 B AH0 D IY0\n"
  "anyone EH1 N IY0 W AH2 N\n"
  "anytime EH1 N IY0 T AY2 M\n"
  "anyways EH1 N IY0 W EY2 Z\n"
  "ap EY2 P IY1\n"
  "apache AH0 P AE1 CH IY0\n"
  "apart AH0 P AA1 R T\n"
  "apartheid AH0 P AA1 R T AY2 T\n"
  "apartment AH0 P AA1 R T M AH0 N T\n"
  "apartments AH0 P AA1 R T M AH0 N T S\n"
  "apathy AE1 P AH0 TH IY0\n"
  "aperture AE1 P ER0 CH ER0\n"
  "apex EY1 P EH2 K S\n"
  "api EY2 P IY2 AY1\n"
  "apocalypse AH0 P AA1 K AH0 L IH2 P S\n"
  "apocalyptic AH0 P AA2 K AH0 L IH1 P T IH0 K\n"
  "apollo AH0 P AA1 L OW0\n"
  "apologies AH0 P AA1 L AH0 JH IY2 Z\n"
  "apologise AH0 P AA1 L AH0 JH AY2 Z\n"
  "apologize AH0 P AA1 L AH0 JH AY2 Z\n"
  "apologized AH0 P AA1 L AH0 JH AY2 Z D\n"
  "apologizing AH0 P AA1 L AH0 JH AY2 Z IH0 NG\n"
  "apology AH0 P AA1 L AH0 JH IY2\n"
  "apostle AH0 P AA1 S AH0 L\n"
  "apostles AH0 P AA1 S AH0 L Z\n"
  "appalachian AE2 P AH0 L EY1 CH AH0 N\n"
  "appalling AH0 P AO1 L IH0 NG\n"
  "apparatus AE2 P ER0 AE1 T AH0 S\n"
  "apparel AH0 P AE1 R AH0 L\n"
  "apparent AH0 P EH1 R AH0 N T\n"
  "apparently AH0 P EH1 R AH0 N T L IY0\n"
  "appeal AH0 P IY1 L\n"
  "appealed AH0 P IY1 L D\n"
  "appealing AH0 P IY1 L IH0 NG\n"
  "appeals AH0 P IY1 L Z\n"
  "appear AH0 P IH1 R\n"
  "appearance AH0 P IH1 R AH0 N S\n"
  "appearances AH0 P IH1 R AH0 N S AH0 Z\n"
  "appeared AH0 P IH1 R D\n"
  "appearing AH0 P IH1 R IH0 NG\n"
  "appears AH0 P IH1 R Z\n"
  "appellate AH0 P EH1 L IH0 T\n"
  "appendix AH0 P EH1 N D IH0 K S\n"
  "appetite AE1 P AH0 T AY2 T\n"
  "applaud AH0 P L AO1 D\n"
  "applause AH0 P L AO1 Z\n"
  "apple AE1 P AH0 L\n"
  "apples AE1 P AH0 L Z\n"
  "appliance AH0 P L AY1 AH0 N S\n"
  "appliances AH0 P L AY1 AH0 N S AH0 Z\n"
  "applicable AE1 P L AH0 K AH0 B AH0 L\n"
  "applicant AE1 P L IH0 K AH0 N T\n"
  "applicants AE1 P L IH0 K AH0 N T S\n"
  "application AE2 P L AH0 K EY1 SH AH0 N\n"
  "applications AE2 P L AH0 K EY1 SH AH0 N Z\n"
  "applied AH0 P L AY1 D\n"
  "applies AH0 P L AY1 Z\n"
  "apply AH0 P L AY1\n"
  "applying AH0 P L AY1 IH0 NG\n"
  "appoint AH0 P OY1 N T\n"
  "appointed AH0 P OY1 N T IH0 D\n"
  "appointing AH0 P OY1 N T IH0 NG\n"
  "appointment AH0 P OY1 N T M AH0 N T\n"
  "appointments AH0 P OY1 N T M AH0 N T S\n"
  "appraisal AH0 P R EY1 Z AH0 L\n"
  "appreciate AH0 P R IY1 SH IY0 EY2 T\n"
  "appreciated AH0 P R IY1 SH IY0 EY2 T IH0 D\n"
  "appreciates AH0 P R IY1 SH IY0 EY2 T S\n"
  "appreciation AH0 P R IY2 SH IY0 EY1 SH AH0 N\n"
  "apprehended AE2 P R IH0 HH EH1 N D IH0 D\n"
  "apprentice AH0 P R EH1 N T AH0 S\n"
  "apprenticeship AH0 P R EH1 N T AH0 S SH IH2 P\n"
  "approach AH0 P R OW1 CH\n"
  "approached AH0 P R OW1 CH T\n"
  "approaches AH0 P R OW1 CH AH0 Z\n"
  "approaching AH0 P R OW1 CH IH0 NG\n"
  "appropriate AH0 P R OW1 P R IY0 AH0 T\n"
  "appropriately AH0 P R OW1 P R IY0 IH0 T L IY0\n"
  "appropriation AH0 P R OW2 P R IY0 EY1 SH AH0 N\n"
  "appropriations AH0 P R OW2 P R IY0 EY1 SH AH0 N Z\n"
  "approval AH0 P R UW1 V AH0 L\n"
  "approve AH0 P R UW1 V\n"
  "approved AH0 P R UW1 V D\n"
  "approves AH0 P R UW1 V Z\n"
  "approving AH0 P R UW1 V IH0 NG\n"
  "approximate AH0 P R AA1 K S AH0 M AH0 T\n"
  "approximately AH0 P R AA1 K S AH0 M AH0 T L IY0\n"
  "approximation AH0 P R AA2 K S AH0 M EY1 SH AH0 N\n"
  "april EY1 P R AH0 L\n"
  "apron EY1 P R AH0 N\n"
  "aqua AE1 K W AH0\n"
  "aquarium AH0 K W EH1 R IY0 AH0 M\n"
  "aquatic AH0 K W AA1 T IH0 K\n"
  "ar AA1 R\n"
  "arab AE1 R AH0 B\n"
  "arabia AH0 R EY1 B IY0 AH0\n"
  "arabian AH0 R EY1 B IY0 AH0 N\n"
  "arabic AE1 R AH0 B IH0 K\n"
  "arabs AE1 R AH0 B Z\n"
  "arbitrary AA1 R B AH0 T R EH2 R IY0\n"
  "arbor AA1 R B ER0\n"
  "archaeological AA2 R K IY0 AH0 L AA1 JH IH0 K AH0 L\n"
  "archaeologists AA2 R K IY0 AA1 L AH0 JH IH0 S T S\n"
  "archaeology AA2 R K IY0 AA1 L AH0 JH IY0\n"
  "archaic AA0 R K EY1 IH0 K\n"
  "archbishop AA1 R CH B IH1 SH AH0 P\n"
  "archer AA1 R CH ER0\n"
  "archers AA1 R CH ER0 Z\n"
  "archery AA1 R CH ER0 IY0\n"
  "archipelago AA2 R K AH0 P EH1 L AH0 G OW2\n"
  "architect AA1 R K AH0 T EH2 K T\n"
  "architects AA1 R K AH0 T EH2 K T S\n"
  "architectural AA2 R K AH0 T EH1 K CH ER0 AH0 L\n"
  "architecture AA1 R K AH0 T EH2 K CH ER0\n"
  "archival AA0 R K AY1 V AH0 L\n"
  "archive AA1 R K AY2 V\n"
  "archived AA1 R K AY2 V D\n"
  "archives AA1 R K AY2 V Z\n"
  "ardent AA1 R D AH0 N T\n"
  "areas EH1 R IY0 AH0 Z\n"
  "arena ER0 IY1 N AH0\n"
  "arenas ER0 IY1 N AH0 Z\n"
  "arent AA1 R AH0 N T\n"
  "argentina AA2 R JH AH0 N T IY1 N AH0\n"
  "argentine AA1 R JH AH0 N T IY2 N\n"
  "arguably AA1 R G Y UW0 AH0 B L IY0\n"
  "argue AA1 R G Y UW0\n"
  "argued AA1 R G Y UW0 D\n"
  "argues AA1 R G Y UW0 Z\n"
  "arguing AA1 R G Y UW0 IH0 NG\n"
  "argument AA1 R G Y AH0 M AH0 N T\n"
  "arguments AA1 R G Y AH0 M AH0 N T S\n"
  "ari AA1 R IY0\n"
  "aria AA1 R IY0 AH0\n"
  "arid AE1 R AH0 D\n"
  "ariel EH1 R IY0 AH0 L\n"
  "arise ER0 AY1 Z\n"
  "arises ER0 AY1 Z AH0 Z\n"
  "arising ER0 AY1 Z IH0 NG\n"
  "aristotle EH1 R AH0 S T AA2 T AH0 L\n"
  "arizona EH2 R IH0 Z OW1 N AH0\n"
  "arkansas AA1 R K AH0 N S AA2\n"
  "armenia AA0 R M IY1 N IY0 AH0\n"
  "armenian AA0 R M IY1 N IY0 AH0 N\n"
  "armies AA1 R M IY0 Z\n"
  "armor AA1 R M ER0\n"
  "armored AA1 R M ER0 D\n"
  "armour AA1 R M ER0\n"
  "arnold AA1 R N AH0 L D\n"
  "aromatic EH2 R AH0 M AE1 T IH0 K\n"
  "arose ER0 OW1 Z\n"
  "around ER0 AW1 N D\n"
  "aroused ER0 AW1 Z D\n"
  "arrange ER0 EY1 N JH\n"
  "arranged ER0 EY1 N JH D\n"
  "arrangement ER0 EY1 N JH M AH0 N T\n"
  "arrangements ER0 EY1 N JH M AH0 N T S\n"
  "arranging ER0 EY1 N JH IH0 NG\n"
  "array ER0 EY1\n"
  "arrays ER0 EY1 Z\n"
  "arrest ER0 EH1 S T\n"
  "arrested ER0 EH1 S T IH0 D\n"
  "arresting ER0 EH1 S T IH0 NG\n"
  "arrests ER0 EH1 S T S\n"
  "arrival ER0 AY1 V AH0 L\n"
  "arrivals ER0 AY1 V AH0 L Z\n"
  "arrive ER0 AY1 V\n"
  "arrived ER0 AY1 V D\n"
  "arrives ER0 AY1 V Z\n"
  "arriving ER0 AY1 V IH0 NG\n"
  "arrogance EH1 R AH0 G AH0 N S\n"
  "arrogant EH1 R AH0 G AH0 N T\n"
  "arrow AE1 R OW0\n"
  "arrows AE1 R OW0 Z\n"
  "arsenal AA1 R S AH0 N AH0 L\n"
  "arson AA1 R S AH0 N\n"
  "arterial AA0 R T IH1 R IY0 AH0 L\n"
  "arteries AA1 R T ER0 IY0 Z\n"
  "artery AA1 R T ER0 IY0\n"
  "arthritis AA0 R TH R AY1 T AH0 S\n"
  "arthur AA1 R TH ER0\n"
  "articulate AA0 R T IH1 K Y AH0 L EY2 T\n"
  "articulated AA0 R T IH1 K Y AH0 L EY2 T IH0 D\n"
  "artifact AA1 R T AH0 F AE2 K T\n"
  "artifacts AA1 R T AH0 F AE2 K T S\n"
  "artificial AA2 R T AH0 F IH1 SH AH0 L\n"
  "artificially AA2 R T AH0 F IH1 SH AH0 L IY0\n"
  "artisan AA1 R T AH0 Z AH0 N\n"
  "artisans AA1 R T AH0 Z AH0 N Z\n"
  "asa AA1 S AH0\n"
  "asap EY1 EH1 S EY1 P IY1\n"
  "asbestos AE0 S B EH1 S T AH0 S\n"
  "ascended AH0 S EH1 N D IH0 D\n"
  "ascending AH0 S EH1 N D IH0 NG\n"
  "ascension AH0 S EH1 N SH AH0 N\n"
  "ascent AH0 S EH1 N T\n"
  "ascertain AE2 S ER0 T EY1 N\n"
  "asean AH0 Z IY1 AH0 N\n"
  "ashamed AH0 SH EY1 M D\n"
  "ashore AH0 SH AO1 R\n"
  "ashton AE1 SH T AH0 N\n"
  "asia EY1 ZH AH0\n"
  "asian EY1 ZH AH0 N\n"
  "asians EY1 ZH AH0 N Z\n"
  "aside AH0 S AY1 D\n"
  "asleep AH0 S L IY1 P\n"
  "asparagus AH0 S P EH1 R AH0 G AH0 S\n"
  "aspen AE1 S P AH0 N\n"
  "aspiration AE2 S P ER0 EY1 SH AH0 N\n"
  "aspirations AE2 S P ER0 EY1 SH AH0 N Z\n"
  "aspire AH0 S P AY1 R\n"
  "aspirin AE1 S P R IH0 N\n"
  "aspiring AH0 S P AY1 R IH0 NG\n"
  "assad AH0 S AA1 D\n"
  "assam AA2 S AA1 M\n"
  "assassin AH0 S AE1 S AH0 N\n"
  "assassinated AH0 S AE1 S AH0 N EY2 T IH0 D\n"
  "assassination AH0 S AE2 S AH0 N EY1 SH AH0 N\n"
  "assassins AH0 S AE1 S AH0 N Z\n"
  "assault AH0 S AO1 L T\n"
  "assaulted AH0 S AO1 L T IH0 D\n"
  "assaulting AH0 S AO1 L T IH0 NG\n"
  "assaults AH0 S AO1 L T S\n"
  "assay AE1 S IY0\n"
  "assemble AH0 S EH1 M B AH0 L\n"
  "assembled AH0 S EH1 M B AH0 L D\n"
  "assemblies AH0 S EH1 M B L IY0 Z\n"
  "assembling AH0 S EH1 M B AH0 L IH0 NG\n"
  "assembly AH0 S EH1 M B L IY0\n"
  "assert AH0 S ER1 T\n"
  "asserted AH0 S ER1 T IH0 D\n"
  "asserting AH0 S ER1 T IH0 NG\n"
  "assertion AH0 S ER1 SH AH0 N\n"
  "assertions AH0 S ER1 SH AH0 N Z\n"
  "asserts AH0 S ER1 T S\n"
  "asses AE1 S AH0 Z\n"
  "assess AH0 S EH1 S\n"
  "assessed AH0 S EH1 S T\n"
  "assessing AH0 S EH1 S IH0 NG\n"
  "assessment AH0 S EH1 S M AH0 N T\n"
  "assessments AH0 S EH1 S M AH0 N T S\n"
  "asshole AE1 S HH OW0 L\n"
  "assholes AE1 S HH OW0 L Z\n"
  "assign AH0 S AY1 N\n"
  "assigned AH0 S AY1 N D\n"
  "assigning AH0 S AY1 N IH0 NG\n"
  "assignment AH0 S AY1 N M AH0 N T\n"
  "assignments AH0 S AY1 N M AH0 N T S\n"
  "assist AH0 S IH1 S T\n"
  "assistance AH0 S IH1 S T AH0 N S\n"
  "assistant AH0 S IH1 S T AH0 N T\n"
  "assistants AH0 S IH1 S T AH0 N T S\n"
  "assisted AH0 S IH1 S T IH0 D\n"
  "assisting AH0 S IH1 S T IH0 NG\n"
  "assists AH0 S IH1 S T S\n"
  "associate AH0 S OW1 S IY0 AH0 T\n"
  "associated AH0 S OW1 S IY0 EY2 T IH0 D\n"
  "associates AH0 S OW1 S IY0 AH0 T S\n"
  "association AH0 S OW2 S IY0 EY1 SH AH0 N\n"
  "associations AH0 S OW2 S IY0 EY1 SH AH0 N Z\n"
  "assorted AH0 S AO1 R T IH0 D\n"
  "assortment AH0 S AO1 R T M AH0 N T\n"
  "assume AH0 S UW1 M\n"
  "assumed AH0 S UW1 M D\n"
  "assumes AH0 S UW1 M Z\n"
  "assuming AH0 S UW1 M IH0 NG\n"
  "assumption AH0 S AH1 M P SH AH0 N\n"
  "assumptions AH0 S AH1 M P SH AH0 N Z\n"
  "assurance AH0 SH UH1 R AH0 N S\n"
  "assurances AH0 SH UH1 R AH0 N S IH0 Z\n"
  "assure AH0 SH UH1 R\n"
  "assured AH0 SH UH1 R D\n"
  "asteroid AE1 S T ER0 OY2 D\n"
  "asthma AE1 Z M AH0\n"
  "aston AE1 S T AH0 N\n"
  "astonished AH0 S T AA1 N IH0 SH T\n"
  "astonishing AH0 S T AA1 N IH0 SH IH0 NG\n"
  "astounding AH0 S T AW1 N D IH0 NG\n"
  "astrology AH0 S T R AA1 L AH0 JH IY0\n"
  "astronaut AE1 S T R AH0 N AA2 T\n"
  "astronauts AE1 S T R AH0 N AO2 T S\n"
  "astronomers AH0 S T R AA1 N AH0 M ER0 Z\n"
  "astronomical AE2 S T R AH0 N AA1 M IH0 K AH0 L\n"
  "astronomy AH0 S T R AA1 N AH0 M IY0\n"
  "astros AE1 S T R OW0 S\n"
  "asylum AH0 S AY1 L AH0 M\n"
  "atheism AH0 TH AY1 S AH0 M\n"
  "atheist EY1 TH IY0 AH0 S T\n"
  "atheists EY1 TH IY0 AH0 S T S\n"
  "athena AH0 TH IY1 N AH0\n"
  "athens AE1 TH AH0 N Z\n"
  "atlanta AE0 T L AE1 N T AH0\n"
  "atlantic AH0 T L AE1 N T IH0 K\n"
  "atlas AE1 T L AH0 S\n"
  "atm EY1 T IY2 EH1 M\n"
  "atmosphere AE1 T M AH0 S F IH2 R\n"
  "atmospheric AE2 T M AH0 S F EH1 R IH0 K\n"
  "atom AE1 T AH0 M\n"
  "atomic AH0 T AA1 M IH0 K\n"
  "atoms AE1 T AH0 M Z\n"
  "atop AH0 T AA1 P\n"
  "atp EY1 T IY1 P IY1\n"
  "atrocities AH0 T R AA1 S AH0 T IY0 Z\n"
  "attach AH0 T AE1 CH\n"
  "attached AH0 T AE1 CH T\n"
  "attaching AH0 T AE1 CH IH0 NG\n"
  "attachment AH0 T AE1 CH M AH0 N T\n"
  "attachments AH0 T AE1 CH M AH0 N T S\n"
  "attack AH0 T AE1 K\n"
  "attacked AH0 T AE1 K T\n"
  "attacker AH0 T AE1 K ER0\n"
  "attackers AH0 T AE1 K ER0 Z\n"
  "attacking AH0 T AE1 K IH0 NG\n"
  "attacks AH0 T AE1 K S\n"
  "attain AH0 T EY1 N\n"
  "attained AH0 T EY1 N D\n"
  "attempt AH0 T EH1 M P T\n"
  "attempted AH0 T EH1 M P T IH0 D\n"
  "attempting AH0 T EH1 M P T IH0 NG\n"
  "attempts AH0 T EH1 M P T S\n"
  "attend AH0 T EH1 N D\n"
  "attendance AH0 T EH1 N D AH0 N S\n"
  "attendant AH0 T EH1 N D AH0 N T\n"
  "attendants AH0 T EH1 N D AH0 N T S\n"
  "attended AH0 T EH1 N D IH0 D\n"
  "attendees AH0 T EH1 N D IY1 Z\n"
  "attending AH0 T EH1 N D IH0 NG\n"
  "attends AH0 T EH1 N D Z\n"
  "attention AH0 T EH1 N SH AH0 N\n"
  "attentive AH0 T EH1 N T IH0 V\n"
  "attest AH0 T EH1 S T\n"
  "attire AH0 T AY1 ER0\n"
  "attitude AE1 T AH0 T UW2 D\n"
  "attitudes AE1 T AH0 T UW2 D Z\n"
  "attorney AH0 T ER1 N IY0\n"
  "attorneys AH0 T ER1 N IY0 Z\n"
  "attract AH0 T R AE1 K T\n"
  "attracted AH0 T R AE1 K T IH0 D\n"
  "attracting AH0 T R AE1 K T IH0 NG\n"
  "attraction AH0 T R AE1 K SH AH0 N\n"
  "attractions AH0 T R AE1 K SH AH0 N Z\n"
  "attractive AH0 T R AE1 K T IH0 V\n"
  "attractiveness AH0 T R AE1 K T IH0 V N AH0 S\n"
  "attracts AH0 T R AE1 K T S\n"
  "attributable AH0 T R IH1 B Y AH0 T AH0 B AH0 L\n"
  "attribute AE1 T R AH0 B Y UW2 T\n"
  "attributed AH0 T R IH1 B Y AH0 T IH0 D\n"
  "attributes AE1 T R AH0 B Y UW2 T S\n"
  "au OW1\n"
  "auburn AA1 B ER0 N\n"
  "auckland AA1 K L AH0 N D\n"
  "auction AA1 K SH AH0 N\n"
  "auctions AA1 K SH AH0 N Z\n"
  "audacity AA0 D AE1 S AH0 T IY0\n"
  "audi AO1 D IY0\n"
  "audible AA1 D AH0 B AH0 L\n"
  "audience AA1 D IY0 AH0 N S\n"
  "audiences AA1 D IY0 AH0 N S AH0 Z\n"
  "audio AA1 D IY0 OW2\n"
  "auditing AA1 D AH0 T IH0 NG\n"
  "audition AA0 D IH1 SH AH0 N\n"
  "auditorium AO2 D AH0 T AO1 R IY0 AH0 M\n"
  "auditors AA1 D AH0 T ER0 Z\n"
  "audits AA1 D AH0 T S\n"
  "aug AO1 G AH0 S T\n"
  "augmented AA0 G M EH1 N T IH0 D\n"
  "august AA1 G AH0 S T\n"
  "augusta AH0 G AH1 S T AH0\n"
  "augustine AA1 G AH0 S T IY2 N\n"
  "augustus AA0 G AH1 S T AH0 S\n"
  "aura AO1 R AH0\n"
  "aurora ER0 AO1 R AH0\n"
  "aus AW1 Z\n"
  "auschwitz AO1 SH W IH0 T S\n"
  "austen AO1 S T IH0 N\n"
  "austin AO1 S T AH0 N\n"
  "australia AO0 S T R EY1 L Y AH0\n"
  "australian AO0 S T R EY1 L Y AH0 N\n"
  "australians AO0 S T R EY1 L Y AH0 N Z\n"
  "austria AO1 S T R IY0 AH0\n"
  "austrian AO1 S T R IY0 AH0 N\n"
  "authentication AO0 TH EH2 N T AH0 K EY1 SH AH0 N\n"
  "authenticity AO2 TH AH0 N T IH1 S IH0 T IY0\n"
  "author AO1 TH ER0\n"
  "authored AO1 TH ER0 D\n"
  "authoritarian AH0 TH AO2 R AH0 T EH1 R IY0 AH0 N\n"
  "authoritative AH0 TH AO1 R AH0 T EY2 T IH0 V\n"
  "authorities AH0 TH AO1 R AH0 T IY0 Z\n"
  "authority AH0 TH AO1 R AH0 T IY0\n"
  "authorization AO2 TH ER0 AH0 Z EY1 SH AH0 N\n"
  "authorize AO1 TH ER0 AY2 Z\n"
  "authorized AO1 TH ER0 AY2 Z D\n"
  "authors AO1 TH ER0 Z\n"
  "autism AO1 T IH2 Z AH0 M\n"
  "auto AO1 T OW0\n"
  "autobiography AO2 T AH0 B AY0 AA1 G R AH0 F IY0\n"
  "autograph AO1 T AH0 G R AE2 F\n"
  "automated AO1 T AH0 M EY2 T IH0 D\n"
  "automatic AO2 T AH0 M AE1 T IH0 K\n"
  "automatically AO2 T AH0 M AE1 T IH0 K L IY0\n"
  "automation AO0 T AH0 M EY1 SH AH0 N\n"
  "automobile AO1 T AH0 M OW0 B IY2 L\n"
  "automobiles AO1 T AH0 M OW0 B IY2 L Z\n"
  "automotive AO2 T AH0 M OW1 T IH0 V\n"
  "autonomous AO0 T AA1 N AH0 M AH0 S\n"
  "autonomy AO0 T AA1 N AH0 M IY0\n"
  "autumn AO1 T AH0 M\n"
  "aux OW1\n"
  "auxiliary AA0 G Z IH1 L Y ER0 IY0\n"
  "av EY2 V IY1\n"
  "ava EY1 V AH0\n"
  "avail AH0 V EY1 L\n"
  "availability AH0 V EY2 L AH0 B IH1 L AH0 T IY0\n"
  "available AH0 V EY1 L AH0 B AH0 L\n"
  "avalanche AE1 V AH0 L AE2 N CH\n"
  "avant AH0 V AA1 N T\n"
  "avatar AE1 V AH0 T AA2 R\n"
  "ave AA1 V EY2\n"
  "avenge AH0 V EH1 N JH\n"
  "avenue AE1 V AH0 N UW2\n"
  "avenues AE1 V AH0 N UW2 Z\n"
  "average AE1 V ER0 IH0 JH\n"
  "averaged AE1 V R AH0 JH D\n"
  "averages AE1 V R IH0 JH IH0 Z\n"
  "averaging AE1 V R IH0 JH IH0 NG\n"
  "aversion AH0 V ER1 ZH AH0 N\n"
  "avery EY1 V ER0 IY0\n"
  "aviation EY2 V IY0 EY1 SH AH0 N\n"
  "aviv AA0 V IY1 V\n"
  "avocado AE2 V AH0 K AA1 D OW0\n"
  "avoid AH0 V OY1 D\n"
  "avoidance AH0 V OY1 D AH0 N S\n"
  "avoided AH0 V OY1 D IH0 D\n"
  "avoiding AH0 V OY1 D IH0 NG\n"
  "avoids AH0 V OY1 D Z\n"
  "avon EY1 V AA0 N\n"
  "awaken AH0 W EY1 K AH0 N\n"
  "awakened AH0 W EY1 K AH0 N D\n"
  "awakening AH0 W EY1 K AH0 N IH0 NG\n"
  "aware AH0 W EH1 R\n"
  "awareness AH0 W EH1 R N AH0 S\n"
  "awesome AA1 S AH0 M\n"
  "awful AA1 F AH0 L\n"
  "awfully AA1 F L IY0\n"
  "awhile AH0 W AY1 L\n"
  "awkward AA1 K W ER0 D\n"
  "awkwardly AO1 K W ER0 D L IY0\n"
  "axe AE1 K S\n"
  "axel AE1 K S AH0 L\n"
  "axes AE1 K S IH2 Z\n"
  "axis AE1 K S AH0 S\n"
  "axle AE1 K S AH0 L\n"
  "ay EY1\n"
  "aye AY1\n"
  "azerbaijan AA2 Z ER0 B AY0 JH AA1 N\n"
  "azure AE1 ZH ER0\n"
  "b B IY1\n"
  "ba B IY2 EY1\n"
  "baba B AH1 B AH0\n"
  "babies B EY1 B IY0 Z\n"
  "babylon B AE1 B AH0 L AA2 N\n"
  "bach B AA1 K\n"
  "bachelor B AE1 CH AH0 L ER0\n"
  "backstage B AE1 K S T EY1 JH\n"
  "backup B AE1 K AH2 P\n"
  "backward B AE1 K W ER0 D\n"
  "backwards B AE1 K W ER0 D Z\n"
  "backyard B AE1 K Y AA2 R D\n"
  "bacon B EY1 K AH0 N\n"
  "bacteria B AE0 K T IH1 R IY0 AH0\n"
  "bacterial B AE0 K T IH1 R IY0 AH0 L\n"
  "baden B EY1 D AH0 N\n"
  "bae B AY1\n"
  "bahamas B AH0 HH AA1 M AH0 Z\n"
  "bahrain B AA0 R EY1 N\n"
  "bakery B EY1 K ER0 IY0\n"
  "balance B AE1 L AH0 N S\n"
  "balanced B AE1 L AH0 N S T\n"
  "balances B AE1 L AH0 N S AH0 Z\n"
  "balancing B AE1 L AH0 N S IH0 NG\n"
  "balcony B AE1 L K AH0 N IY0\n"
  "bali B AA1 L IY0\n"
  "balkans B AO1 L K AH0 N Z\n"
  "ballad B AE1 L AH0 D\n"
  "ballard B AE1 L ER0 D\n"
  "ballet B AE0 L EY1\n"
  "ballistic B AH0 L IH1 S T IH0 K\n"
  "balloon B AH0 L UW1 N\n"
  "balloons B AH0 L UW1 N Z\n"
  "ballot B AE1 L AH0 T\n"
  "ballots B AE1 L AH0 T S\n"
  "balm B AA1 M\n"
  "baltimore B AO1 L T AH0 M AO2 R\n"
  "banana B AH0 N AE1 N AH0\n"
  "bananas B AH0 N AE1 N AH0 Z\n"
  "bandit B AE1 N D AH0 T\n"
  "bandits B AE1 N D AH0 T S\n"
  "bangalore B AE1 NG G AH0 L AO2 R\n"
  "banged B AE1 NG D\n"
  "banging B AE1 NG IH0 NG\n"
  "bangladesh B AE1 NG L AH0 D EH2 SH\n"
  "banquet B AE1 NG K W AH0 T\n"
  "baptism B AE1 P T IH0 Z AH0 M\n"
  "barack B AA1 R AH0 K\n"
  "barbados B AA0 R B EY1 D OW0 S\n"
  "barbara B AA1 R B ER0 AH0\n"
  "barbarian B AA0 R B EH1 R IY0 AH0 N\n"
  "barbarians B AA0 R B EH1 R IY0 AH0 N Z\n"
  "barbecue B AA1 R B IH0 K Y UW2\n"
  "barca B AA1 R K AH0\n"
  "barcelona B AA2 R S IH0 L OW1 N AH0\n"
  "barefoot B EH1 R F UH2 T\n"
  "bargain B AA1 R G AH0 N\n"
  "bargaining B AA1 R G IH0 N IH0 NG\n"
  "bargains B AA1 R G AH0 N Z\n"
  "baroness B EH1 R AH0 N IH0 S\n"
  "baroque B ER0 OW1 K\n"
  "barr B AA1 R\n"
  "barracks B AE1 R AH0 K S\n"
  "barrage B ER0 AA1 ZH\n"
  "barred B AA1 R D\n"
  "barrel B AE1 R AH0 L\n"
  "barrels B AE1 R AH0 L Z\n"
  "barren B AE1 R AH0 N\n"
  "barrett B AE1 R IH0 T\n"
  "barring B AA1 R IH0 NG\n"
  "bartlett B AA1 R T L IH0 T\n"
  "baseball B EY1 S B AO1 L\n"
  "basel B AA1 Z AH0 L\n"
  "baseline B EY1 S L AY2 N\n"
  "basement B EY1 S M AH0 N T\n"
  "basically B EY1 S IH0 K L IY0\n"
  "basil B AE1 Z AH0 L\n"
  "basin B EY1 S AH0 N\n"
  "basins B EY1 S AH0 N Z\n"
  "basket B AE1 S K AH0 T\n"
  "basketball B AE1 S K AH0 T B AO2 L\n"
  "baskets B AE1 S K AH0 T S\n"
  "bastard B AE1 S T ER0 D\n"
  "bastards B AE1 S T ER0 D Z\n"
  "bathing B EY1 DH IH0 NG\n"
  "battalion B AH0 T AE1 L Y AH0 N\n"
  "battered B AE1 T ER0 D\n"
  "batteries B AE1 T ER0 IY0 Z\n"
  "battery B AE1 T ER0 IY0\n"
  "battlefield B AE1 T AH0 L F IY2 L D\n"
  "bauer B AW1 ER0\n"
  "bays B EY1 Z\n"
  "bazaar B AH0 Z AA1 R\n"
  "bbc B IY2 B IY0 S IY1\n"
  "bbq B IY1 B IY0 K Y UW2\n"
  "bc B IY2 S IY1\n"
  "beacon B IY1 K AH0 N\n"
  "bead B IY1 D\n"
  "beads B IY1 D Z\n"
  "bear B EH1 R\n"
  "beard B IH1 R D\n"
  "bearded B IH1 R D AH0 D\n"
  "beards B IH1 R D Z\n"
  "bearer B EH1 R ER0\n"
  "bearing B EH1 R IH0 NG\n"
  "bearings B EH1 R IH0 NG Z\n"
  "bears B EH1 R Z\n"
  "beaten B IY1 T AH0 N\n"
  "beatles B IY1 T AH0 L Z\n"
  "beau B OW1\n"
  "beaumont B OW1 M AO0 N T\n"
  "beauties B Y UW1 T IY0 Z\n"
  "beautiful B Y UW1 T AH0 F AH0 L\n"
  "beautifully B Y UW1 T AH0 F L IY0\n"
  "beauty B Y UW1 T IY0\n"
  "beaver B IY1 V ER0\n"
  "becker B EH1 K ER0\n"
  "beckett B EH1 K IH0 T\n"
  "bedford B EH1 D F ER0 D\n"
  "bedtime B EH1 D T AY2 M\n"
  "bee B IY1\n"
  "been B IH1 N\n"
  "beer B IH1 R\n"
  "beers B IH1 R Z\n"
  "beethoven B EY1 T OW0 V AH0 N\n"
  "beetle B IY1 T AH0 L\n"
  "beetles B IY1 T AH0 L Z\n"
  "beforehand B IH0 F AO1 R HH AE2 N D\n"
  "behalf B IH0 HH AE1 F\n"
  "behavior B IH0 HH EY1 V Y ER0\n"
  "behavioral B IH0 HH EY1 V Y ER0 AH0 L\n"
  "behaviors B IH0 HH EY1 V Y ER0 Z\n"
  "behaviour B IH0 HH EY1 V Y ER0\n"
  "behaviours B IH0 HH EY1 V Y ER0 Z\n"
  "beige B EY1 ZH\n"
  "beijing B EY2 ZH IH1 NG\n"
  "beirut B EY0 R UW1 T\n"
  "belarus B EH0 L AA1 R AH0 S\n"
  "belgian B EH1 L JH AH0 N\n"
  "belgium B EH1 L JH AH0 M\n"
  "believable B AH0 L IY1 V AH0 B AH0 L\n"
  "believer B AH0 L IY1 V ER0\n"
  "believers B AH0 L IY1 V ER0 Z\n"
  "bella B EH1 L AH0\n"
  "bellamy B EH1 L AH0 M IY0\n"
  "belonged B IH0 L AO1 NG D\n"
  "belonging B IH0 L AO1 NG IH0 NG\n"
  "belongings B IH0 L AO1 NG IH0 NG Z\n"
  "bender B EH1 N D ER0\n"
  "benedict B EH1 N AH0 D IH2 K T\n"
  "beneficial B EH2 N AH0 F IH1 SH AH0 L\n"
  "beneficiaries B EH2 N AH0 F IH1 SH IY0 EH2 R IY0 Z\n"
  "beneficiary B EH2 N AH0 F IH1 SH IY0 EH2 R IY0\n"
  "benefit B EH1 N AH0 F IH0 T\n"
  "benefited B EH1 N AH0 F IH2 T IH0 D\n"
  "benefiting B EH1 N AH0 F IH0 T IH0 NG\n"
  "benefits B EH1 N AH0 F IH0 T S\n"
  "benevolent B AH0 N EH1 V AH0 L AH0 N T\n"
  "bengal B EH1 NG G AH0 L\n"
  "bengals B EH1 NG G AH0 L Z\n"
  "benjamin B EH1 N JH AH0 M AH0 N\n"
  "bennett B EH1 N AH0 T\n"
  "benson B EH1 N S AH0 N\n"
  "benton B EH1 N T AH0 N\n"
  "bergen B ER1 G AH0 N\n"
  "berger B ER1 G ER0\n"
  "berkeley B ER1 K L IY0\n"
  "berkshire B ER1 K SH ER0\n"
  "bermuda B ER0 M Y UW1 D AH0\n"
  "bernie B ER1 N IY0\n"
  "bernstein B ER1 N S T AY0 N\n"
  "berries B EH1 R IY0 Z\n"
  "berry B EH1 R IY0\n"
  "beside B IH0 S AY1 D\n"
  "besides B IH0 S AY1 D Z\n"
  "besieged B IH0 S IY1 JH D\n"
  "bestowed B IH0 S T OW1 D\n"
  "beta B EY1 T AH0\n"
  "bethany B EH1 TH AH0 N IY0\n"
  "bethesda B AH0 TH EH1 Z D AH0\n"
  "bethlehem B EH1 TH L IH0 HH EH2 M\n"
  "betray B IH0 T R EY1\n"
  "betrayal B IH0 T R EY1 AH0 L\n"
  "betrayed B IH0 T R EY1 D\n"
  "better B EH1 T ER0\n"
  "between B IH0 T W IY1 N\n"
  "beverage B EH1 V ER0 IH0 JH\n"
  "beverages B EH1 V R IH0 JH IH0 Z\n"
  "beverly B EH1 V ER0 L IY0\n"
  "beware B IH0 W EH1 R\n"
  "bey B EY1\n"
  "beyonce B IH0 Y AO2 N S EY1\n"
  "beyond B IH0 AA1 N D\n"
  "bi B AY1\n"
  "bianca B IY0 AA1 NG K AH0\n"
  "bias B AY1 AH0 S\n"
  "biased B AY1 AH0 S T\n"
  "biases B AY1 AH0 S IH0 Z\n"
  "bible B AY1 B AH0 L\n"
  "bibliography B IH2 B L IY0 AA1 G R AH0 F IY0\n"
  "bicycle B AY1 S IH0 K AH0 L\n"
  "bicycles B AY1 S IH0 K AH0 L Z\n"
  "biden B AY1 D AH0 N\n"
  "biennial B AY0 EH1 N IY0 AH0 L\n"
  "biggest B IH1 G AH0 S T\n"
  "bigotry B IH1 G AH0 T R IY0\n"
  "bikini B IH0 K IY1 N IY0\n"
  "bilateral B AY0 L AE1 T ER0 AH0 L\n"
  "bilingual B AY0 L IH1 NG G W AH0 L\n"
  "billboard B IH1 L B AO2 R D\n"
  "billboards B IH1 L B AO2 R D Z\n"
  "billion B IH1 L Y AH0 N\n"
  "billionaire B IH2 L Y AH0 N EH1 R\n"
  "billionaires B IH2 L Y AH0 N EH1 R Z\n"
  "billions B IH1 L Y AH0 N Z\n"
  "binary B AY1 N ER0 IY0\n"
  "binge B IH1 N JH\n"
  "bio B AY2 OW1\n"
  "biochemistry B AY2 OW0 K EH1 M AH0 S T R IY0\n"
  "biodiversity B AY2 OW0 D AY0 V ER1 S AH0 T IY0\n"
  "biographical B AY2 AH0 G R AE1 F IH0 K AH0 L\n"
  "biography B AY0 AA1 G R AH0 F IY0\n"
  "biological B AY2 AH0 L AA1 JH IH0 K AH0 L\n"
  "biologist B AY0 AA1 L AH0 JH IH0 S T\n"
  "biology B AY0 AA1 L AH0 JH IY0\n"
  "biomass B AY1 AH0 M AE0 S\n"
  "biomedical B AY2 OW0 M EH1 D IH0 K AH0 L\n"
  "biopsy B AY1 AA0 P S IY0\n"
  "bios B AY1 OW0 S\n"
  "biotechnology B AY2 OW0 T EH2 K N AA1 L AH0 JH IY0\n"
  "bipartisan B AY0 P AA1 R T IH0 Z AH0 N\n"
  "bipolar B AY0 P OW1 L ER0\n"
  "birthdays B ER1 TH D EY2 Z\n"
  "bis B IH1 S\n"
  "biscuit B IH1 S K AH0 T\n"
  "biscuits B IH1 S K AH0 T S\n"
  "bisexual B AY2 S EH1 K SH UW0 AH0 L\n"
  "bishop B IH1 SH AH0 P\n"
  "bishops B IH1 SH AH0 P S\n"
  "bison B AY1 S AH0 N\n"
  "bitten B IH1 T AH0 N\n"
  "bitterness B IH1 T ER0 N AH0 S\n"
  "bizarre B AH0 Z AA1 R\n"
  "blackberry B L AE1 K B EH2 R IY0\n"
  "blah B L AA1\n"
  "blanc B L AE1 NG K\n"
  "blanket B L AE1 NG K AH0 T\n"
  "blankets B L AE1 NG K AH0 T S\n"
  "blasphemy B L AE1 S F AH0 M IY0\n"
  "blatant B L EY1 T AH0 N T\n"
  "blazers B L EY1 Z ER0 Z\n"
  "blindness B L AY1 N D N AH0 S\n"
  "blitz B L IH1 T S\n"
  "blizzard B L IH1 Z ER0 D\n"
  "blockbuster B L AA1 K B AH2 S T ER0\n"
  "blog B L AO1 G\n"
  "blogger B L AO1 G ER0\n"
  "bloggers B L AO1 G ER0 Z\n"
  "blogging B L AO1 G IH0 NG\n"
  "blogs B L AO1 G Z\n"
  "blond B L AA1 N D\n"
  "blonde B L AA1 N D\n"
  "blood B L AH1 D\n"
  "blooded B L AH1 D IH0 D\n"
  "bloodshed B L AH1 D SH EH2 D\n"
  "bloody B L AH1 D IY0\n"
  "blouse B L AW1 S\n"
  "blowfang B L OW1 F AE2 NG\n"
  "blueberry B L UW1 B EH2 R IY0\n"
  "blueprint B L UW1 P R IH2 N T\n"
  "bluetooth B L UW1 T UW2 TH\n"
  "blvd B UH1 L AH0 V AA2 R D\n"
  "bmw B IY1 EH2 M D AH1 B AH0 L Y UW0\n"
  "boar B AO1 R\n"
  "board B AO1 R D\n"
  "boarded B AO1 R D AH0 D\n"
  "boarding B AO1 R D IH0 NG\n"
  "boards B AO1 R D Z\n"
  "boardwalk B AO1 R D W AO2 K\n"
  "bodied B AA1 D IY0 D\n"
  "bodies B AA1 D IY0 Z\n"
  "bodily B AA1 D AH0 L IY0\n"
  "bodyguard B AA1 D IY0 G AA2 R D\n"
  "boeing B OW1 IH0 NG\n"
  "bogus B OW1 G AH0 S\n"
  "bohemian B OW0 HH IY1 M IY0 AH0 N\n"
  "bois B W AA1\n"
  "boise B OY1 Z IY0\n"
  "bolivia B AH0 L IH1 V IY0 AH0\n"
  "bollywood B AA1 L IY2 W UH0 D\n"
  "bologna B AH0 L OW1 N IY0\n"
  "bolster B OW1 L S T ER0\n"
  "bolt B OW1 L T\n"
  "bolted B OW1 L T AH0 D\n"
  "bolton B OW1 L T AH0 N\n"
  "bolts B OW1 L T S\n"
  "bomb B AA1 M\n"
  "bombardment B AA0 M B AA1 R D M AH0 N T\n"
  "bombed B AA1 M D\n"
  "bomber B AA1 M ER0\n"
  "bombers B AA1 M ER0 Z\n"
  "bombing B AA1 M IH0 NG\n"
  "bombings B AA1 M IH0 NG Z\n"
  "bombs B AA1 M Z\n"
  "bon B AA1 N\n"
  "bona B OW1 N AH0\n"
  "bond B AA1 N D\n"
  "bondage B AA1 N D IH0 JH\n"
  "bonded B AA1 N D AH0 D\n"
  "bonding B AA1 N D IH0 NG\n"
  "bonds B AA1 N D Z\n"
  "bonfire B AA1 N F AY2 ER0\n"
  "bong B AA1 NG\n"
  "bonnet B AA1 N AH0 T\n"
  "bonnie B AA1 N IY0\n"
  "bono B OW1 N OW0\n"
  "bonus B OW1 N AH0 S\n"
  "bonuses B OW1 N AH0 S IH0 Z\n"
  "bony B OW1 N IY0\n"
  "booklet B UH1 K L IH0 T\n"
  "bordeaux B AO0 R D OW1\n"
  "bordering B AO1 R D ER0 IH0 NG\n"
  "borderline B AO1 R D ER0 L AY2 N\n"
  "boredom B AO1 R D AH0 M\n"
  "borrow B AA1 R OW2\n"
  "borrowed B AA1 R OW2 D\n"
  "borrower B AA1 R OW0 ER0\n"
  "borrowers B AA1 R OW0 ER0 Z\n"
  "borrowing B AA1 R OW0 IH0 NG\n"
  "bosch B AO1 SH\n"
  "bosnia B AA1 Z N IY0 AH0\n"
  "bosses B AO1 S IH0 Z\n"
  "bot B AO1 T\n"
  "botanical B AH0 T AE1 N IH0 K AH0 L\n"
  "botany B AA1 T AH0 N IY0\n"
  "bother B AA1 DH ER0\n"
  "bothered B AA1 DH ER0 D\n"
  "bothering B AA1 DH ER0 IH0 NG\n"
  "bothers B AA1 DH ER0 Z\n"
  "bots B AO1 T S\n"
  "boulder B OW1 L D ER0\n"
  "boulevard B UH1 L AH0 V AA2 R D\n"
  "boundaries B AW1 N D ER0 IY0 Z\n"
  "boundary B AW1 N D ER0 IY0\n"
  "bouquet B UW0 K EY1\n"
  "bourbon B ER1 B AH0 N\n"
  "bourgeois B UH0 R ZH W AA1\n"
  "boutique B UW0 T IY1 K\n"
  "bowel B AW1 AH0 L\n"
  "bowen B OW1 AH0 N\n"
  "bowler B OW1 L ER0\n"
  "bowling B OW1 L IH0 NG\n"
  "bowman B OW1 M AH0 N\n"
  "boxed B AA1 K S T\n"
  "boxer B AA1 K S ER0\n"
  "boxes B AA1 K S AH0 Z\n"
  "boxing B AA1 K S IH0 NG\n"
  "boyfriend B OY1 F R EH2 N D\n"
  "boyfriends B OY1 F R EH2 N D Z\n"
  "boyle B OY1 L\n"
  "boys B OY1 Z\n"
  "bp B IY2 P IY1\n"
  "bra B R AA1\n"
  "bracelet B R EY1 S L AH0 T\n"
  "bracelets B R EY1 S L IH0 T S\n"
  "bracket B R AE1 K IH0 T\n"
  "brackets B R AE1 K AH0 T S\n"
  "bradford B R AE1 D F ER0 D\n"
  "bras B R AE1 S\n"
  "bravery B R EY1 V ER0 IY0\n"
  "bravo B R AA1 V OW0\n"
  "brazil B R AH0 Z IH1 L\n"
  "brazilian B R AH0 Z IH1 L Y AH0 N\n"
  "break B R EY1 K\n"
  "breakdown B R EY1 K D AW2 N\n"
  "breaker B R EY1 K ER0\n"
  "breakers B R EY1 K ER0 Z\n"
  "breakfast B R EH1 K F AH0 S T\n"
  "breaking B R EY1 K IH0 NG\n"
  "breakout B R EY1 K AW2 T\n"
  "breaks B R EY1 K S\n"
  "breakthrough B R EY1 K TH R UW2\n"
  "breakup B R EY1 K AH2 P\n"
  "breast B R EH1 S T\n"
  "breastfeeding B R EH1 S T F IY0 D IH0 NG\n"
  "breasts B R EH1 S T S\n"
  "breath B R EH1 TH\n"
  "breathe B R IY1 DH\n"
  "breathes B R IY1 DH Z\n"
  "breathing B R IY1 DH IH0 NG\n"
  "breaths B R EH1 TH S\n"
  "breathtaking B R EH1 TH T EY2 K IH0 NG\n"
  "brenda B R EH1 N D AH0\n"
  "brendan B R EH1 N D AH0 N\n"
  "brennan B R EH1 N AH0 N\n"
  "brethren B R EH1 DH R AH0 N\n"
  "brewer B R UW1 ER0\n"
  "breweries B R UW1 ER0 IY0 Z\n"
  "brewing B R UW1 IH0 NG\n"
  "brian B R AY1 AH0 N\n"
  "bridal B R AY1 D AH0 L\n"
  "bridget B R IH1 JH AH0 T\n"
  "brigadier B R IH2 G AH0 D IH1 R\n"
  "brighten B R AY1 T AH0 N\n"
  "brightest B R AY1 T AH0 S T\n"
  "brightness B R AY1 T N AH0 S\n"
  "brilliance B R IH1 L Y AH0 N S\n"
  "brilliant B R IH1 L Y AH0 N T\n"
  "brilliantly B R IH1 L Y AH0 N T L IY0\n"
  "bringing B R IH1 NG IH0 NG\n"
  "brisbane B R IH1 Z B EY2 N\n"
  "bristol B R IH1 S T AH0 L\n"
  "britain B R IH1 T AH0 N\n"
  "british B R IH1 T IH0 SH\n"
  "britney B R IY1 T N IY2\n"
  "brittany B R IH1 T AH0 N IY0\n"
  "broad B R AO1 D\n"
  "broadband B R AO1 D B AE2 N D\n"
  "broadcast B R AO1 D K AE2 S T\n"
  "broadcaster B R AO1 D K AE2 S T ER0\n"
  "broadcasters B R AO1 D K AE2 S T ER0 Z\n"
  "broadcasting B R AO1 D K AE2 S T IH0 NG\n"
  "broadcasts B R AO1 D K AE2 S T S\n"
  "broaden B R AO1 D AH0 N\n"
  "broader B R AO1 D ER0\n"
  "broadly B R AO1 D L IY0\n"
  "broadway B R AO1 D W EY2\n"
  "broccoli B R AA1 K AH0 L IY0\n"
  "brochure B R OW0 SH UH1 R\n"
  "brody B R OW1 D IY0\n"
  "broken B R OW1 K AH0 N\n"
  "brokerage B R OW1 K ER0 IH0 JH\n"
  "brokers B R OW1 K ER0 Z\n"
  "broncos B R AA1 NG K OW0 Z\n"
  "bronx B R AA1 NG K S\n"
  "bronze B R AA1 N Z\n"
  "brood B R UW1 D\n"
  "broth B R AO1 TH\n"
  "brothel B R AA1 TH AH0 L\n"
  "brow B R AW1\n"
  "brown B R AW1 N\n"
  "browne B R AW1 N\n"
  "browning B R AW1 N IH0 NG\n"
  "browns B R AW1 N Z\n"
  "brows B R AW1 Z\n"
  "browse B R AW1 Z\n"
  "browser B R AW1 Z ER0\n"
  "browsing B R AW1 Z IH0 NG\n"
  "bruised B R UW1 Z D\n"
  "bruises B R UW1 Z AH0 Z\n"
  "brunswick B R AH1 N Z W IH0 K\n"
  "brussels B R AH1 S AH0 L Z\n"
  "bryan B R AY1 AH0 N\n"
  "bryant B R AY1 AH0 N T\n"
  "bryce B R AY1 S\n"
  "bs B IY2 EH1 S\n"
  "bt B IY1 T IY1\n"
  "bubba B AH1 B AH0\n"
  "buchanan B Y UW0 K AE1 N AH0 N\n"
  "bucket B AH1 K AH0 T\n"
  "buckets B AH1 K AH0 T S\n"
  "budapest B UW1 D AH0 P EH2 S T\n"
  "buddha B UW1 D AH0\n"
  "buddhism B UW1 D IH0 Z AH0 M\n"
  "buddhist B UW1 D AH0 S T\n"
  "buddies B AH1 D IY0 Z\n"
  "budget B AH1 JH IH0 T\n"
  "budgeting B AH1 JH IH0 T IH0 NG\n"
  "budgets B AH1 JH IH0 T S\n"
  "buenos B W EY1 N OW0 S\n"
  "buffalo B AH1 F AH0 L OW2\n"
  "buffet B AH1 F AH0 T\n"
  "buildup B IH1 L D AH2 P\n"
  "bulgaria B AH0 L G EH1 R IY0 AH0\n"
  "bulgarian B AH0 L G EH1 R IY0 AH0 N\n"
  "bull B UH1 L\n"
  "bulldog B UH1 L D AO2 G\n"
  "bulldogs B UH1 L D AO2 G Z\n"
  "bullet B UH1 L AH0 T\n"
  "bulletin B UH1 L IH0 T AH0 N\n"
  "bulletproof B UH1 L AH0 T P R UW2 F\n"
  "bullets B UH1 L AH0 T S\n"
  "bullied B UH1 L IY0 D\n"
  "bullies B UH1 L IY0 Z\n"
  "bullock B UH1 L AH0 K\n"
  "bullpen B UH1 L P EH2 N\n"
  "bulls B UH1 L Z\n"
  "bullshit B UH1 L SH IH2 T\n"
  "bully B UH1 L IY0\n"
  "bullying B UH1 L IY0 IH0 NG\n"
  "bungalow B AH1 NG G AH0 L OW2\n"
  "burden B ER1 D AH0 N\n"
  "burdens B ER1 D AH0 N Z\n"
  "bureau B Y UH1 R OW0\n"
  "bureaucracy B Y UH0 R AA1 K R AH0 S IY0\n"
  "bureaucratic B Y UH2 R AH0 K R AE1 T IH0 K\n"
  "burger B ER1 G ER0\n"
  "burgers B ER1 G ER0 Z\n"
  "burgess B ER1 JH AH0 S\n"
  "burglary B ER1 G L ER0 IY0\n"
  "burial B EH1 R IY0 AH0 L\n"
  "buried B EH1 R IY0 D\n"
  "burma B ER1 M AH0\n"
  "burmese B ER0 M IY1 Z\n"
  "burnett B ER0 N EH1 T\n"
  "burrito B ER0 IY1 T OW0\n"
  "bury B EH1 R IY0\n"
  "burying B EH1 R IY0 IH0 NG\n"
  "busch B UH1 SH\n"
  "buses B AH1 S IH0 Z\n"
  "bush B UH1 SH\n"
  "bushes B UH1 SH AH0 Z\n"
  "busiest B IH1 Z IY0 AH0 S T\n"
  "business B IH1 Z N AH0 S\n"
  "businesses B IH1 Z N AH0 S AH0 Z\n"
  "businessman B IH1 Z N AH0 S M AE2 N\n"
  "businessmen B IH1 Z N IH0 S M EH2 N\n"
  "busy B IH1 Z IY0\n"
  "butch B UH1 CH\n"
  "butcher B UH1 CH ER0\n"
  "butler B AH1 T L ER0\n"
  "butterflies B AH1 T ER0 F L AY2 Z\n"
  "butterfly B AH1 T ER0 F L AY2\n"
  "buttons B AH1 T AH0 N Z\n"
  "buy B AY1\n"
  "buys B AY1 Z\n"
  "by B AY1\n"
  "bye B AY1\n"
  "byrne B ER1 N\n"
  "bytes B AY1 T S\n"
  "byzantine B IH1 Z AH0 N T AY2 N\n"
  "c S IY1\n"
  "ca K AH1\n"
  "cabin K AE1 B AH0 N\n"
  "cabinet K AE1 B AH0 N AH0 T\n"
  "cabinets K AE1 B AH0 N AH0 T S\n"
  "cabins K AE1 B AH0 N Z\n"
  "cache K AE1 SH\n"
  "cadet K AH0 D EH1 T\n"
  "cadets K AH0 D EH1 T S\n"
  "cadillac K AE1 D AH0 L AE2 K\n"
  "caesar S IY1 Z ER0\n"
  "cafe K AH0 F EY1\n"
  "cafes K AE2 F EY1 Z\n"
  "cafeteria K AE2 F AH0 T IH1 R IY0 AH0\n"
  "cairo K AY1 R OW0\n"
  "calais K AH0 L EY1\n"
  "calcium K AE1 L S IY0 AH0 M\n"
  "calculate K AE1 L K Y AH0 L EY2 T\n"
  "calculated K AE1 L K Y AH0 L EY2 T IH0 D\n"
  "calculating K AE1 L K Y AH0 L EY2 T IH0 NG\n"
  "calculation K AE2 L K Y AH0 L EY1 SH AH0 N\n"
  "calculations K AE2 L K Y AH0 L EY1 SH AH0 N Z\n"
  "calculator K AE1 L K Y AH0 L EY2 T ER0\n"
  "calculus K AE1 L K Y AH0 L AH0 S\n"
  "calcutta K AE2 L K AH1 T AH0\n"
  "caleb K EY1 L AH0 B\n"
  "calendar K AE1 L AH0 N D ER0\n"
  "calendars K AE1 L AH0 N D ER0 Z\n"
  "calf K AE1 F\n"
  "calgary K AE1 L G ER0 IY0\n"
  "cali K AA1 L IY0\n"
  "caliber K AE1 L AH0 B ER0\n"
  "calibration K AE2 L AH0 B R EY1 SH AH0 N\n"
  "california K AE2 L AH0 F AO1 R N Y AH0\n"
  "call K AO1 L\n"
  "calling K AO1 L IH0 NG\n"
  "calm K AA1 M\n"
  "calmed K AA1 M D\n"
  "calming K AA1 M IH0 NG\n"
  "calmly K AA1 M L IY0\n"
  "calorie K AE1 L ER0 IY0\n"
  "calories K AE1 L ER0 IY0 Z\n"
  "calves K AE1 V Z\n"
  "calvin K AE1 L V AH0 N\n"
  "cambodia K AE2 M B OW1 D IY0 AH0\n"
  "cambodian K AE2 M B OW1 D IY0 AH0 N\n"
  "cambridge K EY1 M B R IH0 JH\n"
  "camden K AE1 M D AH0 N\n"
  "camel K AE1 M AH0 L\n"
  "camels K AE1 M AH0 L Z\n"
  "cameo K AE1 M IY0 OW2\n"
  "camera K AE1 M ER0 AH0\n"
  "cameraman K AE1 M ER0 AH0 M AH0 N\n"
  "cameras K AE1 M ER0 AH0 Z\n"
  "camille K AH0 M IY1 L\n"
  "camouflage K AE1 M AH0 F L AA2 ZH\n"
  "campaign K AE0 M P EY1 N\n"
  "campaigned K AE0 M P EY1 N D\n"
  "campaigning K AE0 M P EY1 N IH0 NG\n"
  "campaigns K AE0 M P EY1 N Z\n"
  "campbell K AE1 M B AH0 L\n"
  "campuses K AE1 M P AH0 S AH0 Z\n"
  "canada K AE1 N AH0 D AH0\n"
  "canadian K AH0 N EY1 D IY0 AH0 N\n"
  "canadians K AH0 N EY1 D IY0 AH0 N Z\n"
  "canal K AH0 N AE1 L\n"
  "canals K AH0 N AE1 L Z\n"
  "canary K AH0 N EH1 R IY0\n"
  "canberra K AE2 N B EH1 R AH0\n"
  "cancel K AE1 N S AH0 L\n"
  "canceled K AE1 N S AH0 L D\n"
  "cancellation K AE2 N S AH0 L EY1 SH AH0 N\n"
  "cancelled K AE1 N S AH0 L D\n"
  "cancelling K AE1 N S AH0 L IH0 NG\n"
  "candidacy K AE1 N D IH0 D AH0 S IY0\n"
  "candidate K AE1 N D AH0 D EY0 T\n"
  "candidates K AE1 N D AH0 D EY0 T S\n"
  "canine K EY1 N AY2 N\n"
  "cannabis K AE1 N AH0 B AH0 S\n"
  "cannons K AE1 N AH0 N Z\n"
  "canoe K AH0 N UW1\n"
  "canonical K AH0 N AA1 N AH0 K AH0 L\n"
  "canopy K AE1 N AH0 P IY0\n"
  "canterbury K AE1 N T ER0 B EH2 R IY0\n"
  "canucks K EY1 N AH0 K S\n"
  "canvas K AE1 N V AH0 S\n"
  "canyon K AE1 N Y AH0 N\n"
  "capabilities K EY2 P AH0 B IH1 L AH0 T IY0 Z\n"
  "capability K EY2 P AH0 B IH1 L AH0 T IY0\n"
  "capable K EY1 P AH0 B AH0 L\n"
  "capacities K AH0 P AE1 S AH0 T IY0 Z\n"
  "capacity K AH0 P AE1 S AH0 T IY0\n"
  "capita K AE1 P IH0 T AH0\n"
  "capitalism K AE1 P IH0 T AH0 L IH2 Z AH0 M\n"
  "capitalist K AE1 P AH0 T AH0 L IH0 S T\n"
  "capitalists K AE1 P AH0 T AH0 L IH0 S T S\n"
  "capitalize K AE1 P AH0 T AH0 L AY2 Z\n"
  "capitol K AE1 P IH0 T AH0 L\n"
  "capsule K AE1 P S AH0 L\n"
  "capsules K AE1 P S AH0 L Z\n"
  "captain K AE1 P T AH0 N\n"
  "captains K AE1 P T AH0 N Z\n"
  "captivity K AE0 P T IH1 V AH0 T IY0\n"
  "cara K EH1 R AH0\n"
  "caracas K ER0 AA1 K AH0 S\n"
  "caramel K EH1 R AH0 M AH0 L\n"
  "caravan K AE1 R AH0 V AE2 N\n"
  "carbohydrates K AA2 R B OW0 HH AY1 D R EY0 T S\n"
  "cardboard K AA1 R D B AO2 R D\n"
  "cardiac K AA1 R D IY0 AE2 K\n"
  "cardinals K AA1 R D AH0 N AH0 L Z\n"
  "cardio K AA1 R D IY0 OW0\n"
  "cardiovascular K AA2 R D IY0 OW0 V AE1 S K Y AH0 L ER0\n"
  "career K ER0 IH1 R\n"
  "careers K ER0 IH1 R Z\n"
  "careful K EH1 R F AH0 L\n"
  "carefully K EH1 R F AH0 L IY0\n"
  "careless K EH1 R L AH0 S\n"
  "caretaker K EH1 R T EY2 K ER0\n"
  "caribbean K ER0 IH1 B IY0 AH0 N\n"
  "carla K AA1 R L AA0\n"
  "carlisle K AA1 R L AY2 L\n"
  "carlos K AA1 R L OW0 S\n"
  "carmen K AA1 R M AH0 N\n"
  "carnegie K AA1 R N AH0 G IY0\n"
  "carnival K AA1 R N AH0 V AH0 L\n"
  "carol K AE1 R AH0 L\n"
  "carole K AE1 R AH0 L\n"
  "carolina K EH2 R AH0 L AY1 N AH0\n"
  "caroline K EH1 R AH0 L AY2 N\n"
  "carolyn K EH1 R AH0 L IH0 N\n"
  "carpenter K AA1 R P AH0 N T ER0\n"
  "carpet K AA1 R P AH0 T\n"
  "carpets K AA1 R P AH0 T S\n"
  "carr K AA1 R\n"
  "carriage K AE1 R IH0 JH\n"
  "carriages K AE1 R IH0 JH IH0 Z\n"
  "carrie K EH1 R IY0\n"
  "carries K AE1 R IY0 Z\n"
  "carroll K AE1 R AH0 L\n"
  "carrot K AE1 R AH0 T\n"
  "carrots K AE1 R AH0 T S\n"
  "cartilage K AA1 R T AH0 L AH0 JH\n"
  "cartridges K AA1 R T R AH0 JH AH0 Z\n"
  "cary K EH1 R IY0\n"
  "cas K AE1 S\n"
  "casa K AA1 S AH0\n"
  "cashier K AE0 SH IH1 R\n"
  "casino K AH0 S IY1 N OW0\n"
  "casinos K AH0 S IY1 N OW0 Z\n"
  "casket K AE1 S K AH0 T\n"
  "cassandra K AH0 S AE1 N D R AH0\n"
  "cassette K AH0 S EH1 T\n"
  "castle K AE1 S AH0 L\n"
  "castles K AE1 S AH0 L Z\n"
  "casual K AE1 ZH AH0 W AH0 L\n"
  "casually K AE1 ZH AH0 W AH0 L IY0\n"
  "casualties K AE1 ZH AH0 W AH0 L T IY0 Z\n"
  "casualty K AE1 ZH AH0 W AH0 L T IY0\n"
  "catalan K AE1 T AH0 L AH0 N\n"
  "catalog K AE1 T AH0 L AO0 G\n"
  "catalogue K AE1 T AH0 L AO2 G\n"
  "catalonia K AE2 T AH0 L OW1 N Y AH0\n"
  "catalyst K AE1 T AH0 L AH0 S T\n"
  "catastrophe K AH0 T AE1 S T R AH0 F IY0\n"
  "catastrophic K AE2 T AH0 S T R AA1 F IH0 K\n"
  "catcher K AE1 CH ER2\n"
  "categories K AE1 T AH0 G AO2 R IY0 Z\n"
  "categorized K AE1 T AH0 G ER0 AY2 Z D\n"
  "category K AE1 T AH0 G AO2 R IY0\n"
  "catering K EY1 T ER0 IH0 NG\n"
  "cathedral K AH0 TH IY1 D R AH0 L\n"
  "catherine K AE1 TH ER0 AH0 N\n"
  "catholic K AE1 TH L IH0 K\n"
  "catholicism K AH0 TH AO1 L AH0 S IH2 Z AH0 M\n"
  "catholics K AE1 TH L IH0 K S\n"
  "caucasian K AO0 K EY1 ZH AH0 N\n"
  "caucasus K AO1 K AH0 S AH0 S\n"
  "cavaliers K AE2 V AH0 L IH1 R Z\n"
  "cavalry K AE1 V AH0 L R IY0\n"
  "cavities K AE1 V IH0 T IY0 Z\n"
  "cavity K AE1 V AH0 T IY0\n"
  "cb S IY2 B IY1\n"
  "cbc S IY2 B IY2 S IY1\n"
  "cbs S IY2 B IY2 EH1 S\n"
  "cc S IY2 S IY1\n"
  "cctv S IY1 S IY2 T IY1 V IY2\n"
  "cd S IY2 D IY1\n"
  "cdc S IY2 D IY2 S IY1\n"
  "cds S IY2 D IY1 Z\n"
  "ce S IY2 IY1\n"
  "cease S IY1 S\n"
  "ceased S IY1 S T\n"
  "ceasefire S IY1 S F AY1 ER0\n"
  "ceases S IY1 S IH0 Z\n"
  "cecil S IY1 S AH0 L\n"
  "cecilia S IH0 S IY1 L Y AH0\n"
  "cedar S IY1 D ER0\n"
  "celebrate S EH1 L AH0 B R EY2 T\n"
  "celebrated S EH1 L AH0 B R EY2 T IH0 D\n"
  "celebrates S EH1 L AH0 B R EY2 T S\n"
  "celebrating S EH1 L AH0 B R EY2 T IH0 NG\n"
  "celebration S EH2 L AH0 B R EY1 SH AH0 N\n"
  "celebrations S EH2 L AH0 B R EY1 SH AH0 N Z\n"
  "celebrities S AH0 L EH1 B R IH0 T IY0 Z\n"
  "celebrity S AH0 L EH1 B R IH0 T IY0\n"
  "celestial S AH0 L EH1 S CH AH0 L\n"
  "cello CH EH1 L OW0\n"
  "cellular S EH1 L Y AH0 L ER0\n"
  "celsius S EH1 L S IY0 AH0 S\n"
  "cement S AH0 M EH1 N T\n"
  "cemented S AH0 M EH1 N T IH0 D\n"
  "cemetery S EH1 M AH0 T EH2 R IY0\n"
  "censored S EH1 N S ER0 D\n"
  "censorship S EH1 N S ER0 SH IH2 P\n"
  "centenary S EH1 N T AH0 N EH2 R IY0\n"
  "centennial S EH0 N T EH1 N IY0 AH0 L\n"
  "centered S EH1 N T ER0 D\n"
  "centralized S EH1 N T R AH0 L AY2 Z D\n"
  "centre S EH1 N T ER0\n"
  "centres S EH1 N T ER0 Z\n"
  "centuries S EH1 N CH ER0 IY0 Z\n"
  "century S EH1 N CH ER0 IY0\n"
  "ceo S IY1 IY2 OW1\n"
  "ceramic S ER0 AE1 M IH0 K\n"
  "ceramics S ER0 AE1 M IH0 K S\n"
  "cereal S IH1 R IY0 AH0 L\n"
  "cerebral S EH1 R AH0 B R AH0 L\n"
  "ceremonial S EH2 R AH0 M OW1 N IY0 AH0 L\n"
  "ceremonies S EH1 R AH0 M OW2 N IY0 Z\n"
  "ceremony S EH1 R AH0 M OW2 N IY0\n"
  "certain S ER1 T AH0 N\n"
  "certainly S ER1 T AH0 N L IY0\n"
  "certainty S ER1 T AH0 N T IY0\n"
  "certificate S ER0 T IH1 F IH0 K AH0 T\n"
  "certificates S ER0 T IH1 F IH0 K AH0 T S\n"
  "certification S ER2 T AH0 F AH0 K EY1 SH AH0 N\n"
  "certifications S ER2 T AH0 F AH0 K EY1 SH AH0 N Z\n"
  "certified S ER1 T AH0 F AY2 D\n"
  "cesar S IY1 Z ER0\n"
  "cgi S IY2 G IY2 AY1\n"
  "cha CH AA1\n"
  "chai CH AY1\n"
  "chairman CH EH1 R M AH0 N\n"
  "challenge CH AE1 L AH0 N JH\n"
  "challenged CH AE1 L AH0 N JH D\n"
  "challenger CH AE1 L AH0 N JH ER0\n"
  "challenges CH AE1 L AH0 N JH IH0 Z\n"
  "challenging CH AE1 L AH0 N JH IH0 NG\n"
  "chamber CH EY1 M B ER0\n"
  "chamberlain CH EY1 M B ER0 L AH0 N\n"
  "chambers CH EY1 M B ER0 Z\n"
  "champagne SH AE0 M P EY1 N\n"
  "champion CH AE1 M P IY0 AH0 N\n"
  "champions CH AE1 M P IY0 AH0 N Z\n"
  "championship CH AE1 M P IY0 AH0 N SH IH2 P\n"
  "championships CH AE1 M P IY0 AH0 N SH IH2 P S\n"
  "chancellor CH AE1 N S AH0 L ER0\n"
  "chandler CH AE1 N D L ER0\n"
  "chanel SH AH0 N EH1 L\n"
  "channel CH AE1 N AH0 L\n"
  "channels CH AE1 N AH0 L Z\n"
  "chaos K EY1 AA0 S\n"
  "chaotic K EY0 AA1 T IH0 K\n"
  "chapel CH AE1 P AH0 L\n"
  "chaplain CH AE1 P L AH0 N\n"
  "chapman CH AE1 P M AH0 N\n"
  "character K EH1 R IH0 K T ER0\n"
  "characteristic K EH2 R AH0 K T ER0 IH1 S T IH0 K\n"
  "characteristics K EH2 R AH0 K T ER0 IH1 S T IH0 K S\n"
  "characterization K EH2 R AH0 K T ER0 IH0 Z EY1 SH AH0 N\n"
  "characterize K EH1 R AH0 K T ER0 AY2 Z\n"
  "characterized K EH1 R AH0 K T ER0 AY2 Z D\n"
  "characters K AE1 R AH0 K T ER0 Z\n"
  "chariot CH EH1 R IY0 AH0 T\n"
  "charisma K ER0 IH1 Z M AH0\n"
  "charismatic K EH0 R IH0 Z M AE1 T IH0 K\n"
  "charitable CH AE1 R AH0 T AH0 B AH0 L\n"
  "charities CH EH1 R AH0 T IY0 Z\n"
  "charleston CH AA1 R L S T AH0 N\n"
  "charlie CH AA1 R L IY0\n"
  "charlotte SH AA1 R L AH0 T\n"
  "charlottesville SH AA1 R L AH0 T S V IH2 L\n"
  "chartered CH AA1 R T ER0 D\n"
  "chassis CH AE1 S IY0\n"
  "chateau SH AE0 T OW1\n"
  "chatham CH AE1 T AH0 M\n"
  "chattanooga CH AE2 T AH0 N UW1 G AH0\n"
  "che CH EY1\n"
  "cheapest CH IY1 P AH0 S T\n"
  "cheer CH IH1 R\n"
  "cheered CH IH1 R D\n"
  "cheerful CH IH1 R F AH0 L\n"
  "cheering CH IH1 R IH0 NG\n"
  "cheerleader CH IH1 R L IY2 D ER0\n"
  "cheers CH IH1 R Z\n"
  "cheesy CH IY1 Z IY0\n"
  "chef SH EH1 F\n"
  "chefs SH EH1 F S\n"
  "chelsea CH EH1 L S IY0\n"
  "chem K EH1 M\n"
  "chemical K EH1 M AH0 K AH0 L\n"
  "chemicals K EH1 M IH0 K AH0 L Z\n"
  "chemist K EH1 M IH0 S T\n"
  "chemistry K EH1 M AH0 S T R IY0\n"
  "chemists K EH1 M AH0 S T S\n"
  "chemo K IY1 M OW0\n"
  "chemotherapy K IY2 M OW0 TH EH1 R AH0 P IY0\n"
  "cheney CH EY1 N IY0\n"
  "chennai CH EH1 N AY2\n"
  "cheque CH EH1 K\n"
  "cher SH EH1 R\n"
  "cherokee CH EH1 R AH0 K IY2\n"
  "cherries CH EH1 R IY0 Z\n"
  "cherry CH EH1 R IY0\n"
  "cheryl SH EH1 R AH0 L\n"
  "chesapeake CH EH1 S AH0 P IY2 K\n"
  "cheshire CH EH1 SH ER0\n"
  "chestnut CH EH1 S N AH2 T\n"
  "chevrolet SH EH2 V R AH0 L EY1\n"
  "chevron SH EH1 V R AH0 N\n"
  "chewing CH UW1 IH0 NG\n"
  "cheyenne SH AY0 EH1 N\n"
  "chi K AY1\n"
  "chiang CH AE1 NG\n"
  "chic SH IY1 K\n"
  "chicago SH AH0 K AA1 G OW2\n"
  "chicken CH IH1 K AH0 N\n"
  "chickens CH IH1 K AH0 N Z\n"
  "childbirth CH AY1 L D B ER2 TH\n"
  "children CH IH1 L D R AH0 N\n"
  "chile CH IH1 L IY0\n"
  "chilean CH IH1 L IY0 AH0 N\n"
  "chili CH IH1 L IY0\n"
  "china CH AY1 N AH0\n"
  "chinatown CH AY1 N AH0 T AW2 N\n"
  "chinese CH AY0 N IY1 Z\n"
  "chloe K L OW1 IY0\n"
  "chlorine K L AO1 R IY0 N\n"
  "chocolate CH AO1 K L AH0 T\n"
  "chocolates CH AO1 K L AH0 T S\n"
  "choir K W AY1 ER0\n"
  "cholera K AA1 L ER0 AH0\n"
  "cholesterol K AH0 L EH1 S T ER0 AO2 L\n"
  "chord K AO1 R D\n"
  "chords K AO1 R D Z\n"
  "choreography K AO2 R IY0 AA1 G R AH0 F IY0\n"
  "chorus K AO1 R AH0 S\n"
  "chosen CH OW1 Z AH0 N\n"
  "chow CH AW1\n"
  "chris K R IH1 S\n"
  "christ K R AY1 S T\n"
  "christchurch K R AY1 S T CH ER0 CH\n"
  "christian K R IH1 S CH AH0 N\n"
  "christianity K R IH2 S CH IY0 AE1 N IH0 T IY0\n"
  "christians K R IH1 S CH AH0 N Z\n"
  "christina K R IH0 S T IY1 N AH0\n"
  "christine K R IH0 S T IY1 N\n"
  "christmas K R IH1 S M AH0 S\n"
  "christopher K R IH1 S T AH0 F ER0\n"
  "chromosome K R OW1 M AH0 S OW2 M\n"
  "chromosomes K R OW1 M AH0 Z OW2 M Z\n"
  "chronic K R AA1 N IH0 K\n"
  "chronicle K R AA1 N IH0 K AH0 L\n"
  "chronicles K R AA1 N IH0 K AH0 L Z\n"
  "chronological K R AA2 N AH0 L AA1 JH IH0 K AH0 L\n"
  "chrysler K R AY1 S L ER0\n"
  "cia S IY1 AY1 EY1\n"
  "cigar S IH0 G AA1 R\n"
  "cigarette S IH2 G ER0 EH1 T\n"
  "cigarettes S IH2 G ER0 EH1 T S\n"
  "cincinnati S IH2 N S AH0 N AE1 T IY0\n"
  "cinderella S IH2 N D ER0 EH1 L AH0\n"
  "cindy S IH1 N D IY0\n"
  "cinema S IH1 N AH0 M AH0\n"
  "cinemas S IH1 N AH0 M AH0 Z\n"
  "cinematic S IH2 N AH0 M AE1 T IH0 K\n"
  "cinnamon S IH1 N AH0 M AH0 N\n"
  "cio S IY2 AY2 OW1\n"
  "circa S ER1 K AH0\n"
  "circuit S ER1 K AH0 T\n"
  "circuits S ER1 K AH0 T S\n"
  "circular S ER1 K Y AH0 L ER0\n"
  "circulated S ER1 K Y AH0 L EY2 T IH0 D\n"
  "circulating S ER1 K Y AH0 L EY2 T IH0 NG\n"
  "circulation S ER1 K Y AH0 L EY2 SH AH0 N\n"
  "citadel S IH1 T AH0 D EH2 L\n"
  "citation S AY0 T EY1 SH AH0 N\n"
  "citations S AY0 T EY1 SH AH0 N Z\n"
  "cities S IH1 T IY0 Z\n"
  "citizen S IH1 T AH0 Z AH0 N\n"
  "citizens S IH1 T AH0 Z AH0 N Z\n"
  "citizenship S IH1 T IH0 Z AH0 N SH IH2 P\n"
  "city S IH1 T IY0\n"
  "civic S IH1 V IH0 K\n"
  "civil S IH1 V AH0 L\n"
  "civilian S AH0 V IH1 L Y AH0 N\n"
  "civilians S AH0 V IH1 L Y AH0 N Z\n"
  "civilization S IH2 V AH0 L IH0 Z EY1 SH AH0 N\n"
  "civilizations S IH2 V AH0 L IH0 Z EY1 SH AH0 N Z\n"
  "civilized S IH1 V AH0 L AY2 Z D\n"
  "claimants K L EY1 M AH0 N T S\n"
  "clara K L AE1 R AH0\n"
  "clarence K L EH1 R AH0 N S\n"
  "clarification K L EH2 R AH0 F AH0 K EY1 SH AH0 N\n"
  "clarified K L EH1 R AH0 F AY2 D\n"
  "clarify K L EH1 R AH0 F AY2\n"
  "classification K L AE2 S AH0 F AH0 K EY1 SH AH0 N\n"
  "classified K L AE1 S AH0 F AY2 D\n"
  "classify K L AE1 S AH0 F AY2\n"
  "claudia K L AO1 D IY0 AH0\n"
  "claudio K L AO1 D IY0 OW2\n"
  "claus K L AO1 Z\n"
  "cleanliness K L EH1 N L IY0 N IH0 S\n"
  "cleanse K L EH1 N Z\n"
  "cleansing K L EH1 N Z IH0 NG\n"
  "cleanup K L IY1 N AH2 P\n"
  "clear K L IH1 R\n"
  "clearance K L IH1 R AH0 N S\n"
  "cleared K L IH1 R D\n"
  "clearer K L IH1 R ER0\n"
  "clearing K L IH1 R IH0 NG\n"
  "clearly K L IH1 R L IY0\n"
  "clears K L IH1 R Z\n"
  "clement K L EH1 M AH0 N T\n"
  "cleveland K L IY1 V L AH0 N D\n"
  "client K L AY1 AH0 N T\n"
  "clients K L AY1 AH0 N T S\n"
  "clifford K L IH1 F ER0 D\n"
  "climate K L AY1 M AH0 T\n"
  "climates K L AY1 M AH0 T S\n"
  "climax K L AY1 M AE2 K S\n"
  "climb K L AY1 M\n"
  "climbed K L AY1 M D\n"
  "climbers K L AY1 M ER0 Z\n"
  "climbing K L AY1 M IH0 NG\n"
  "climbs K L AY1 M Z\n"
  "clinging K L IH1 NG IH0 NG\n"
  "clinic K L IH1 N IH0 K\n"
  "clinicians K L IH0 N IH1 SH AH0 N Z\n"
  "clinics K L IH1 N IH0 K S\n"
  "clogged K L AO1 G D\n"
  "closely K L OW1 S L IY0\n"
  "closest K L OW1 S AH0 S T\n"
  "closet K L AA1 Z AH0 T\n"
  "closure K L OW1 ZH ER0\n"
  "closures K L OW1 ZH ER0 Z\n"
  "cloth K L AO1 TH\n"
  "clothed K L OW1 DH D\n"
  "clothes K L OW1 DH Z\n"
  "clothing K L OW1 DH IH0 NG\n"
  "clover K L OW1 V ER0\n"
  "clown K L AW1 N\n"
  "clowns K L AW1 N Z\n"
  "clubhouse K L AH1 B HH AW2 S\n"
  "clueless K L UW1 L AH0 S\n"
  "clumsy K L AH1 M Z IY0\n"
  "clyde K L AY1 D\n"
  "cnn S IY1 EH1 N EH1 N\n"
  "coalition K OW2 AH0 L IH1 SH AH0 N\n"
  "coarse K AO1 R S\n"
  "coastline K OW1 S T L AY2 N\n"
  "cobalt K OW1 B AO2 L T\n"
  "cobra K OW1 B R AH0\n"
  "coca K OW1 K AH0\n"
  "cocaine K OW0 K EY1 N\n"
  "coco K OW1 K OW2\n"
  "cocoa K OW1 K OW0\n"
  "coconut K OW1 K AH0 N AH2 T\n"
  "cody K OW1 D IY0\n"
  "coefficient K OW2 AH0 F IH1 SH AH0 N T\n"
  "coercion K OW0 ER1 SH AH0 N\n"
  "cohen K OW1 AH0 N\n"
  "coherent K OW0 HH IH1 R AH0 N T\n"
  "cohesion K OW0 HH IY1 ZH AH0 N\n"
  "cohesive K OW0 HH IY1 S IH0 V\n"
  "cohort K OW1 HH AO0 R T\n"
  "coincide K OW2 IH0 N S AY1 D\n"
  "coincided K OW2 AH0 N S AY1 D AH0 D\n"
  "coincidence K OW0 IH1 N S IH0 D AH0 N S\n"
  "cola K OW1 L AH0\n"
  "colbert K OW1 L B ER0 T\n"
  "colby K OW1 L B IY0\n"
  "coleman K OW1 L M AH0 N\n"
  "coli K OW1 L IY0\n"
  "colin K OW1 L IH0 N\n"
  "collaborate K AH0 L AE1 B ER0 EY2 T\n"
  "collaborated K AH0 L AE1 B ER0 EY2 T IH0 D\n"
  "collaborating K AH0 L AE1 B ER0 EY2 T IH0 NG\n"
  "collaboration K AH0 L AE2 B ER0 EY1 SH AH0 N\n"
  "collaborations K AA2 L AH0 B ER0 EY1 SH AH0 N Z\n"
  "collaborative K AH0 L AE1 B ER0 EY2 T IH0 V\n"
  "collaborators K AH0 L AE1 B ER0 EY2 T ER0 Z\n"
  "collage K AH0 L AA1 ZH\n"
  "collagen K AA1 L AH0 G AH0 N\n"
  "collapse K AH0 L AE1 P S\n"
  "collapsed K AH0 L AE1 P S T\n"
  "collapses K AH0 L AE1 P S IH0 Z\n"
  "collapsing K AH0 L AE1 P S IH0 NG\n"
  "collateral K AH0 L AE1 T ER0 AH0 L\n"
  "colleagues K AA1 L IY0 G Z\n"
  "collect K AH0 L EH1 K T\n"
  "collected K AH0 L EH1 K T AH0 D\n"
  "collecting K AH0 L EH1 K T IH0 NG\n"
  "collection K AH0 L EH1 K SH AH0 N\n"
  "collections K AH0 L EH1 K SH AH0 N Z\n"
  "collective K AH0 L EH1 K T IH0 V\n"
  "collectively K AH0 L EH1 K T IH0 V L IY0\n"
  "collector K AH0 L EH1 K T ER0\n"
  "collectors K AH0 L EH1 K T ER0 Z\n"
  "collects K AH0 L EH1 K T S\n"
  "college K AA1 L IH0 JH\n"
  "colleges K AA1 L IH0 JH IH0 Z\n"
  "collegiate K AH0 L IY1 JH IH0 T\n"
  "collide K AH0 L AY1 D\n"
  "collided K AH0 L AY1 D IH0 D\n"
  "collier K AA1 L Y ER0\n"
  "collision K AH0 L IH1 ZH AH0 N\n"
  "collisions K AH0 L IH1 ZH AH0 N Z\n"
  "collusion K AH0 L UW1 ZH AH0 N\n"
  "colo K OW1 L OW0\n"
  "cologne K AH0 L OW1 N\n"
  "colombia K AH0 L AH1 M B IY0 AH0\n"
  "colombian K AH0 L AH1 M B IY0 AH0 N\n"
  "colombo K AH0 L AH1 M B OW0\n"
  "colon K OW1 L AH0 N\n"
  "colonel K ER1 N AH0 L\n"
  "colonial K AH0 L OW1 N IY0 AH0 L\n"
  "colonialism K AH0 L OW1 N IY0 AH0 L IH2 Z AH0 M\n"
  "colonies K AA1 L AH0 N IY0 Z\n"
  "color K AH1 L ER0\n"
  "colorado K AA2 L ER0 AA1 D OW0\n"
  "colored K AH1 L ER0 D\n"
  "colorful K AH1 L ER0 F AH0 L\n"
  "coloring K AH1 L ER0 IH0 NG\n"
  "colors K AH1 L ER0 Z\n"
  "colossal K AH0 L AA1 S AH0 L\n"
  "colour K AH1 L ER0\n"
  "coloured K AH1 L ER0 D\n"
  "colours K AH1 L ER0 Z\n"
  "colt K OW1 L T\n"
  "colts K OW1 L T S\n"
  "columbia K AH0 L AH1 M B IY0 AH0\n"
  "columbus K AH0 L AH1 M B AH0 S\n"
  "column K AA1 L AH0 M\n"
  "columnist K AA1 L AH0 M N AH0 S T\n"
  "columns K AA1 L AH0 M Z\n"
  "coma K OW1 M AH0\n"
  "comb K OW1 M\n"
  "combating K AH0 M B AE1 T IH0 NG\n"
  "combination K AA2 M B AH0 N EY1 SH AH0 N\n"
  "combinations K AA2 M B AH0 N EY1 SH AH0 N Z\n"
  "combine K AA1 M B AY0 N\n"
  "combined K AH0 M B AY1 N D\n"
  "combines K AH0 M B AY1 N Z\n"
  "combining K AH0 M B AY1 N IH0 NG\n"
  "combustion K AH0 M B AH1 S CH AH0 N\n"
  "comeback K AH1 M B AE2 K\n"
  "comedian K AH0 M IY1 D IY0 AH0 N\n"
  "comedians K AH0 M IY1 D IY0 AH0 N Z\n"
  "comedic K AH0 M IY1 D IH0 K\n"
  "comedies K AA1 M AH0 D IY0 Z\n"
  "comedy K AA1 M AH0 D IY0\n"
  "comet K AA1 M AH0 T\n"
  "comfort K AH1 M F ER0 T\n"
  "comfortable K AH1 M F ER0 T AH0 B AH0 L\n"
  "comfortably K AH1 M F ER0 T AH0 B L IY0\n"
  "comforting K AH1 M F ER0 T IH0 NG\n"
  "comforts K AH1 M F ER0 T S\n"
  "comfy K AH1 M F IY0\n"
  "coming K AH1 M IH0 NG\n"
  "comma K AA1 M AH0\n"
  "command K AH0 M AE1 N D\n"
  "commanded K AH0 M AE1 N D IH0 D\n"
  "commander K AH0 M AE1 N D ER0\n"
  "commanders K AH0 M AE1 N D ER0 Z\n"
  "commanding K AH0 M AE1 N D IH0 NG\n"
  "commandments K AH0 M AE1 N D M AH0 N T S\n"
  "commando K AH0 M AE1 N D OW2\n"
  "commands K AH0 M AE1 N D Z\n"
  "commemorate K AH0 M EH1 M ER0 EY2 T\n"
  "commemoration K AH0 M EH2 M ER0 EY1 SH AH0 N\n"
  "commence K AH0 M EH1 N S\n"
  "commenced K AH0 M EH1 N S T\n"
  "commencement K AH0 M EH1 N S M AH0 N T\n"
  "commencing K AH0 M EH1 N S IH0 NG\n"
  "commend K AH0 M EH1 N D\n"
  "commended K AH0 M EH1 N D IH0 D\n"
  "commentaries K AA1 M AH0 N T EH2 R IY0 Z\n"
  "commentary K AA1 M AH0 N T EH2 R IY0\n"
  "commentator K AA1 M AH0 N T EY2 T ER0\n"
  "commentators K AA1 M AH0 N T EY2 T ER0 Z\n"
  "commented K AA1 M EH0 N T AH0 D\n"
  "commerce K AA1 M ER0 S\n"
  "commercial K AH0 M ER1 SH AH0 L\n"
  "commercially K AH0 M ER1 SH AH0 L IY0\n"
  "commercials K AH0 M ER1 SH AH0 L Z\n"
  "commission K AH0 M IH1 SH AH0 N\n"
  "commissioned K AH0 M IH1 SH AH0 N D\n"
  "commissioner K AH0 M IH1 SH AH0 N ER0\n"
  "commissioners K AH0 M IH1 SH AH0 N ER0 Z\n"
  "commissioning K AH0 M IH1 SH AH0 N IH0 NG\n"
  "commissions K AH0 M IH1 SH AH0 N Z\n"
  "commit K AH0 M IH1 T\n"
  "commitment K AH0 M IH1 T M AH0 N T\n"
  "commitments K AH0 M IH1 T M AH0 N T S\n"
  "commits K AH0 M IH1 T S\n"
  "committed K AH0 M IH1 T IH0 D\n"
  "committee K AH0 M IH1 T IY0\n"
  "committees K AH0 M IH1 T IY0 Z\n"
  "committing K AH0 M IH1 T IH0 NG\n"
  "commodities K AH0 M AA1 D AH0 T IY0 Z\n"
  "commodity K AH0 M AA1 D AH0 T IY0\n"
  "commodore K AA1 M AH0 D AO2 R\n"
  "common K AA1 M AH0 N\n"
  "commonly K AA1 M AH0 N L IY0\n"
  "commonplace K AA1 M AH0 N P L EY2 S\n"
  "commons K AA1 M AH0 N Z\n"
  "commonwealth K AA1 M AH0 N W EH2 L TH\n"
  "communal K AH0 M Y UW1 N AH0 L\n"
  "communicate K AH0 M Y UW1 N AH0 K EY2 T\n"
  "communicated K AH0 M Y UW1 N AH0 K EY2 T IH0 D\n"
  "communicating K AH0 M Y UW1 N AH0 K EY2 T IH0 NG\n"
  "communication K AH0 M Y UW2 N AH0 K EY1 SH AH0 N\n"
  "communications K AH0 M Y UW2 N AH0 K EY1 SH AH0 N Z\n"
  "communion K AH0 M Y UW1 N Y AH0 N\n"
  "communism K AA1 M Y AH0 N IH2 Z AH0 M\n"
  "communist K AA1 M Y AH0 N AH0 S T\n"
  "communists K AA1 M Y AH0 N AH0 S T S\n"
  "communities K AH0 M Y UW1 N AH0 T IY0 Z\n"
  "community K AH0 M Y UW1 N AH0 T IY0\n"
  "commute K AH0 M Y UW1 T\n"
  "commuter K AH0 M Y UW1 T ER0\n"
  "commuting K AH0 M Y UW1 T IH0 NG\n"
  "companies K AH1 M P AH0 N IY2 Z\n"
  "companion K AH0 M P AE1 N Y AH0 N\n"
  "companions K AH0 M P AE1 N Y AH0 N Z\n"
  "company K AH1 M P AH0 N IY2\n"
  "comparable K AA1 M P ER0 AH0 B AH0 L\n"
  "comparative K AH0 M P EH1 R AH0 T IH0 V\n"
  "comparatively K AH0 M P EH1 R AH0 T IH0 V L IY0\n"
  "compare K AH0 M P EH1 R\n"
  "compared K AH0 M P EH1 R D\n"
  "compares K AH0 M P EH1 R Z\n"
  "comparing K AH0 M P EH1 R IH0 NG\n"
  "comparison K AH0 M P EH1 R AH0 S AH0 N\n"
  "comparisons K AH0 M P EH1 R AH0 S AH0 N Z\n"
  "compartment K AH0 M P AA1 R T M AH0 N T\n"
  "compass K AH1 M P AH0 S\n"
  "compassion K AH0 M P AE1 SH AH0 N\n"
  "compassionate K AH0 M P AE1 SH AH0 N AH0 T\n"
  "compatibility K AH0 M P AE2 T AH0 B IH1 L AH0 T IY2\n"
  "compatible K AH0 M P AE1 T AH0 B AH0 L\n"
  "compel K AH0 M P EH1 L\n"
  "compelled K AH0 M P EH1 L D\n"
  "compelling K AH0 M P EH1 L IH0 NG\n"
  "compensate K AA1 M P AH0 N S EY2 T\n"
  "compensated K AA1 M P AH0 N S EY2 T AH0 D\n"
  "compensation K AA2 M P AH0 N S EY1 SH AH0 N\n"
  "compete K AH0 M P IY1 T\n"
  "competed K AH0 M P IY1 T IH0 D\n"
  "competence K AA1 M P AH0 T IH0 N S\n"
  "competency K AA1 M P AH0 T IH0 N S IY0\n"
  "competent K AA1 M P AH0 T IH0 N T\n"
  "competing K AH0 M P IY1 T IH0 NG\n"
  "competition K AA2 M P AH0 T IH1 SH AH0 N\n"
  "competitions K AA2 M P AH0 T IH1 SH AH0 N Z\n"
  "competitive K AH0 M P EH1 T AH0 T IH0 V\n"
  "competitiveness K AH0 M P EH1 T IH0 T IH0 V N IH0 S\n"
  "competitor K AH0 M P EH1 T AH0 T ER0\n"
  "competitors K AH0 M P EH1 T AH0 T ER0 Z\n"
  "compilation K AA2 M P AH0 L EY1 SH AH0 N\n"
  "compile K AH0 M P AY1 L\n"
  "compiled K AH0 M P AY1 L D\n"
  "compiler K AH0 M P AY1 L ER0\n"
  "compiling K AH0 M P AY1 L IH0 NG\n"
  "complain K AH0 M P L EY1 N\n"
  "complained K AH0 M P L EY1 N D\n"
  "complaining K AH0 M P L EY1 N IH0 NG\n"
  "complains K AH0 M P L EY1 N Z\n"
  "complaint K AH0 M P L EY1 N T\n"
  "complaints K AH0 M P L EY1 N T S\n"
  "complement K AA1 M P L AH0 M AH0 N T\n"
  "complementary K AA2 M P L AH0 M EH1 N T R IY0\n"
  "complete K AH0 M P L IY1 T\n"
  "completed K AH0 M P L IY1 T AH0 D\n"
  "completely K AH0 M P L IY1 T L IY0\n"
  "completes K AH0 M P L IY1 T S\n"
  "completing K AH0 M P L IY1 T IH0 NG\n"
  "completion K AH0 M P L IY1 SH AH0 N\n"
  "complexes K AA1 M P L EH0 K S AH0 Z\n"
  "complexion K AH0 M P L EH1 K SH AH0 N\n"
  "complexities K AH0 M P L EH1 K S IH0 T IY0 Z\n"
  "complexity K AH0 M P L EH1 K S AH0 T IY0\n"
  "compliance K AH0 M P L AY1 AH0 N S\n"
  "compliant K AH0 M P L AY1 AH0 N T\n"
  "complicate K AA1 M P L AH0 K EY2 T\n"
  "complicated K AA1 M P L AH0 K EY2 T AH0 D\n"
  "complication K AA2 M P L AH0 K EY1 SH AH0 N\n"
  "complications K AA2 M P L AH0 K EY1 SH AH0 N Z\n"
  "complied K AH0 M P L AY1 D\n"
  "compliment K AA1 M P L AH0 M EH0 N T\n"
  "complimentary K AA2 M P L AH0 M EH1 N T ER0 IY0\n"
  "compliments K AA1 M P L AH0 M EH0 N T S\n"
  "comply K AH0 M P L AY1\n"
  "component K AH0 M P OW1 N AH0 N T\n"
  "components K AH0 M P OW1 N AH0 N T S\n"
  "compose K AH0 M P OW1 Z\n"
  "composed K AH0 M P OW1 Z D\n"
  "composer K AH0 M P OW1 Z ER0\n"
  "composers K AH0 M P OW1 Z ER0 Z\n"
  "composing K AH0 M P OW1 Z IH0 NG\n"
  "composite K AH0 M P AA1 Z AH0 T\n"
  "composition K AA2 M P AH0 Z IH1 SH AH0 N\n"
  "compositions K AA2 M P AH0 Z IH1 SH AH0 N Z\n"
  "compounded K AH0 M P AW1 N D AH0 D\n"
  "comprehend K AA2 M P R IY0 HH EH1 N D\n"
  "comprehension K AA2 M P R IY0 HH EH1 N SH AH0 N\n"
  "comprehensive K AA2 M P R IY0 HH EH1 N S IH0 V\n"
  "compressed K AH0 M P R EH1 S T\n"
  "compression K AH0 M P R EH1 SH AH0 N\n"
  "compressor K AH0 M P R EH1 S ER0\n"
  "comprise K AH0 M P R AY1 Z\n"
  "comprised K AH0 M P R AY1 Z D\n"
  "comprises K AH0 M P R AY1 Z AH0 Z\n"
  "comprising K AH0 M P R AY1 Z IH0 NG\n"
  "compromise K AA1 M P R AH0 M AY2 Z\n"
  "compromised K AA1 M P R AH0 M AY2 Z D\n"
  "compromises K AA1 M P R AH0 M AY2 Z IH0 Z\n"
  "compromising K AA1 M P R AH0 M AY2 Z IH0 NG\n"
  "compton K AA1 M P T AH0 N\n"
  "compulsive K AH0 M P AH1 L S IH0 V\n"
  "compulsory K AH0 M P AH1 L S ER0 IY0\n"
  "computation K AA2 M P Y AH0 T EY1 SH AH0 N\n"
  "compute K AH0 M P Y UW1 T\n"
  "computed K AH0 M P Y UW1 T AH0 D\n"
  "computer K AH0 M P Y UW1 T ER0\n"
  "computers K AH0 M P Y UW1 T ER0 Z\n"
  "computing K AH0 M P Y UW1 T IH0 NG\n"
  "comrade K AA1 M R AE2 D\n"
  "comrades K AA1 M R AE2 D Z\n"
  "conan K OW1 N AH0 N\n"
  "conceal K AH0 N S IY1 L\n"
  "concealed K AH0 N S IY1 L D\n"
  "concede K AH0 N S IY1 D\n"
  "conceded K AH0 N S IY1 D IH0 D\n"
  "conceive K AH0 N S IY1 V\n"
  "conceived K AH0 N S IY1 V D\n"
  "concentrate K AA1 N S AH0 N T R EY2 T\n"
  "concentrated K AA1 N S AH0 N T R EY2 T IH0 D\n"
  "concentrating K AA1 N S AH0 N T R EY2 T IH0 NG\n"
  "concentration K AA2 N S AH0 N T R EY1 SH AH0 N\n"
  "concentrations K AA2 N S AH0 N T R EY1 SH AH0 N Z\n"
  "conception K AH0 N S EH1 P SH AH0 N\n"
  "conceptual K AH0 N S EH1 P CH UW0 AH0 L\n"
  "concern K AH0 N S ER1 N\n"
  "concerned K AH0 N S ER1 N D\n"
  "concerning K AH0 N S ER1 N IH0 NG\n"
  "concerns K AH0 N S ER1 N Z\n"
  "concert K AA1 N S ER0 T\n"
  "concerted K AH0 N S ER1 T AH0 D\n"
  "concerto K AH0 N CH EH1 R T OW0\n"
  "concerts K AA1 N S ER0 T S\n"
  "concession K AH0 N S EH1 SH AH0 N\n"
  "concessions K AH0 N S EH1 SH AH0 N Z\n"
  "concise K AH0 N S AY1 S\n"
  "conclude K AH0 N K L UW1 D\n"
  "concluded K AH0 N K L UW1 D AH0 D\n"
  "concludes K AH0 N K L UW1 D Z\n"
  "concluding K AH0 N K L UW1 D IH0 NG\n"
  "conclusion K AH0 N K L UW1 ZH AH0 N\n"
  "conclusions K AH0 N K L UW1 ZH AH0 N Z\n"
  "conclusive K AH0 N K L UW1 S IH0 V\n"
  "concurrent K AH0 N K ER1 AH0 N T\n"
  "concurrently K AH0 N K ER1 AH0 N T L IY0\n"
  "concussion K AH0 N K AH1 SH AH0 N\n"
  "condemn K AH0 N D EH1 M\n"
  "condemnation K AA2 N D AH0 M N EY1 SH AH0 N\n"
  "condemned K AH0 N D EH1 M D\n"
  "condemning K AH0 N D EH1 M IH0 NG\n"
  "condensed K AH0 N D EH1 N S T\n"
  "condition K AH0 N D IH1 SH AH0 N\n"
  "conditional K AH0 N D IH1 SH AH0 N AH0 L\n"
  "conditioned K AH0 N D IH1 SH AH0 N D\n"
  "conditioner K AH0 N D IH1 SH AH0 N ER0\n"
  "conditioning K AH0 N D IH1 SH AH0 N IH0 NG\n"
  "conditions K AH0 N D IH1 SH AH0 N Z\n"
  "condolences K AH0 N D OW1 L AH0 N S AH0 Z\n"
  "condom K AA1 N D AH0 M\n"
  "condoms K AA1 N D AH0 M Z\n"
  "conducted K AH0 N D AH1 K T AH0 D\n"
  "conducting K AH0 N D AH1 K T IH0 NG\n"
  "conductor K AH0 N D AH1 K T ER0\n"
  "conductors K AH0 N D AH1 K T ER0 Z\n"
  "conducts K AH0 N D AH1 K T S\n"
  "confederate K AH0 N F EH1 D ER0 AH0 T\n"
  "confederation K AH0 N F EH2 D ER0 EY1 SH AH0 N\n"
  "conference K AA1 N F ER0 AH0 N S\n"
  "conferences K AA1 N F ER0 AH0 N S AH0 Z\n"
  "conferred K AH0 N F ER1 D\n"
  "confess K AH0 N F EH1 S\n"
  "confessed K AH0 N F EH1 S T\n"
  "confession K AH0 N F EH1 SH AH0 N\n"
  "confessions K AH0 N F EH1 SH AH0 N Z\n"
  "confidence K AA1 N F AH0 D AH0 N S\n"
  "confident K AA1 N F AH0 D AH0 N T\n"
  "confidential K AA2 N F AH0 D EH1 N SH AH0 L\n"
  "confidentiality K AA2 N F AH0 D EH2 N SH IY0 AE1 L AH0 T IY0\n"
  "confidently K AA1 N F AH0 D AH0 N T L IY0\n"
  "configuration K AH0 N F IH2 G Y ER0 EY1 SH AH0 N\n"
  "configurations K AH0 N F IH2 G Y ER0 EY1 SH AH0 N Z\n"
  "confined K AH0 N F AY1 N D\n"
  "confinement K AH0 N F AY1 N M AH0 N T\n"
  "confirm K AH0 N F ER1 M\n"
  "confirmation K AA2 N F ER0 M EY1 SH AH0 N\n"
  "confirmed K AH0 N F ER1 M D\n"
  "confirming K AH0 N F ER1 M IH0 NG\n"
  "confirms K AH0 N F ER1 M Z\n"
  "confiscated K AA1 N F AH0 S K EY2 T AH0 D\n"
  "conflicting K AH0 N F L IH1 K T IH0 NG\n"
  "conform K AH0 N F AO1 R M\n"
  "confront K AH0 N F R AH1 N T\n"
  "confrontation K AA2 N F R AH0 N T EY1 SH AH0 N\n"
  "confronted K AH0 N F R AH1 N T AH0 D\n"
  "confronting K AH0 N F R AH1 N T IH0 NG\n"
  "confuse K AH0 N F Y UW1 Z\n"
  "confused K AH0 N F Y UW1 Z D\n"
  "confusing K AH0 N F Y UW1 Z IH0 NG\n"
  "confusion K AH0 N F Y UW1 ZH AH0 N\n"
  "congenital K AH0 N JH EH1 N AH0 T AH0 L\n"
  "congestion K AH0 N JH EH1 S CH AH0 N\n"
  "conglomerate K AH0 N G L AA1 M ER0 AH0 T\n"
  "congrats K AH0 N G R AE1 T S\n"
  "congratulate K AH0 N G R AE1 CH AH0 L EY2 T\n"
  "congratulations K AH0 N G R AE2 CH AH0 L EY1 SH AH0 N Z\n"
  "congregation K AA2 NG G R AH0 G EY1 SH AH0 N\n"
  "congregations K AA2 NG G R AH0 G EY1 SH AH0 N Z\n"
  "congress K AA1 NG G R AH0 S\n"
  "congressional K AH0 N G R EH1 SH AH0 N AH0 L\n"
  "congressman K AA1 NG G R AH0 S M AH0 N\n"
  "conjecture K AH0 N JH EH1 K CH ER0\n"
  "conjunction K AH0 N JH AH1 NG K SH AH0 N\n"
  "connect K AH0 N EH1 K T\n"
  "connected K AH0 N EH1 K T IH0 D\n"
  "connecticut K AH0 N EH1 T AH0 K AH0 T\n"
  "connecting K AH0 N EH1 K T IH0 NG\n"
  "connection K AH0 N EH1 K SH AH0 N\n"
  "connections K AH0 N EH1 K SH AH0 N Z\n"
  "connectivity K AH0 N EH0 K T IH1 V IH0 T IY0\n"
  "connector K AH0 N EH1 K T ER0\n"
  "connects K AH0 N EH1 K T S\n"
  "connie K AO1 N IY0\n"
  "connolly K AO1 N AH0 L IY0\n"
  "connor K AA1 N ER0\n"
  "conquer K AA1 NG K ER0\n"
  "conquered K AA1 NG K ER0 D\n"
  "conquering K AA1 NG K ER0 IH0 NG\n"
  "conquest K AA1 NG K W EH0 S T\n"
  "conscience K AA1 N SH AH0 N S\n"
  "conscious K AA1 N SH AH0 S\n"
  "consciously K AA1 N SH AH0 S L IY0\n"
  "consciousness K AA1 N SH AH0 S N AH0 S\n"
  "consecutive K AH0 N S EH1 K Y AH0 T IH0 V\n"
  "consensus K AH0 N S EH1 N S AH0 S\n"
  "consent K AH0 N S EH1 N T\n"
  "consequence K AA1 N S AH0 K W AH0 N S\n"
  "consequences K AA1 N S AH0 K W EH2 N S AH0 Z\n"
  "consequently K AA1 N S AH0 K W AH0 N T L IY0\n"
  "conservation K AA2 N S ER0 V EY1 SH AH0 N\n"
  "conservatism K AH0 N S ER1 V AH0 T IH2 Z AH0 M\n"
  "conservative K AH0 N S ER1 V AH0 T IH0 V\n"
  "conservatives K AH0 N S ER1 V AH0 T IH0 V Z\n"
  "conservatory K AH0 N S ER1 V AH0 T AO0 R IY0\n"
  "conserve K AH0 N S ER1 V\n"
  "consider K AH0 N S IH1 D ER0\n"
  "considerable K AH0 N S IH1 D ER0 AH0 B AH0 L\n"
  "considerably K AH0 N S IH1 D ER0 AH0 B L IY0\n"
  "considerate K AH0 N S IH1 D ER0 AH0 T\n"
  "consideration K AH0 N S IH2 D ER0 EY1 SH AH0 N\n"
  "considerations K AH0 N S IH2 D ER0 EY1 SH AH0 N Z\n"
  "considered K AH0 N S IH1 D ER0 D\n"
  "considering K AH0 N S IH1 D ER0 IH0 NG\n"
  "considers K AH0 N S IH1 D ER0 Z\n"
  "consist K AH0 N S IH1 S T\n"
  "consisted K AH0 N S IH1 S T AH0 D\n"
  "consistency K AH0 N S IH1 S T AH0 N S IY0\n"
  "consistent K AH0 N S IH1 S T AH0 N T\n"
  "consistently K AH0 N S IH1 S T AH0 N T L IY0\n"
  "consisting K AH0 N S IH1 S T IH0 NG\n"
  "consists K AH0 N S IH1 S T S\n"
  "consolation K AA2 N S AH0 L EY1 SH AH0 N\n"
  "consoles K AH0 N S OW1 L Z\n"
  "consolidate K AH0 N S AA1 L IH0 D EY2 T\n"
  "consolidated K AH0 N S AA1 L AH0 D EY2 T AH0 D\n"
  "consolidation K AH0 N S AA2 L AH0 D EY1 SH AH0 N\n"
  "consortium K AH0 N S AO1 R SH IY0 AH0 M\n"
  "conspicuous K AH0 N S P IH1 K Y UW0 AH0 S\n"
  "conspiracy K AH0 N S P IH1 R AH0 S IY0\n"
  "constable K AA1 N S T AH0 B AH0 L\n"
  "constance K AA1 N S T AH0 N S\n"
  "constant K AA1 N S T AH0 N T\n"
  "constantine K AA1 N S T AH0 N T IY2 N\n"
  "constantinople K AA2 N S T AE0 N T AH0 N OW1 P AH0 L\n"
  "constantly K AA1 N S T AH0 N T L IY0\n"
  "constellation K AA2 N S T AH0 L EY1 SH AH0 N\n"
  "constituencies K AH0 N S T IH1 CH UW0 AH0 N S IY0 Z\n"
  "constituency K AH0 N S T IH1 CH UW0 AH0 N S IY0\n"
  "constituent K AH0 N S T IH1 CH UW0 AH0 N T\n"
  "constituents K AH0 N S T IH1 CH UW0 AH0 N T S\n"
  "constitute K AA1 N S T AH0 T UW2 T\n"
  "constituted K AA1 N S T AH0 T UW2 T AH0 D\n"
  "constitutes K AA1 N S T AH0 T UW2 T S\n"
  "constitution K AA2 N S T AH0 T UW1 SH AH0 N\n"
  "constitutional K AA2 N S T AH0 T UW1 SH AH0 N AH0 L\n"
  "constrained K AH0 N S T R EY1 N D\n"
  "constraint K AH0 N S T R EY1 N T\n"
  "constraints K AH0 N S T R EY1 N T S\n"
  "construct K AH0 N S T R AH1 K T\n"
  "constructed K AH0 N S T R AH1 K T AH0 D\n"
  "constructing K AH0 N S T R AH1 K T IH0 NG\n"
  "construction K AH0 N S T R AH1 K SH AH0 N\n"
  "constructions K AH0 N S T R AH1 K SH AH0 N Z\n"
  "constructive K AH0 N S T R AH1 K T IH0 V\n"
  "constructs K AH0 N S T R AH1 K T S\n"
  "construed K AH0 N S T R UW1 D\n"
  "consul K AA1 N S AH0 L\n"
  "consular K AA1 N S AH0 L ER0\n"
  "consulate K AA1 N S AH0 L AH0 T\n"
  "consult K AH0 N S AH1 L T\n"
  "consultancy K AH0 N S AH1 L T AH0 N S IY0\n"
  "consultant K AH0 N S AH1 L T AH0 N T\n"
  "consultants K AH0 N S AH1 L T AH0 N T S\n"
  "consultation K AA2 N S AH0 L T EY1 SH AH0 N\n"
  "consultations K AA2 N S AH0 L T EY1 SH AH0 N Z\n"
  "consulted K AH0 N S AH1 L T AH0 D\n"
  "consulting K AH0 N S AH1 L T IH0 NG\n"
  "consume K AH0 N S UW1 M\n"
  "consumed K AH0 N S UW1 M D\n"
  "consumer K AH0 N S UW1 M ER0\n"
  "consumers K AH0 N S UW1 M ER0 Z\n"
  "consuming K AH0 N S UW1 M IH0 NG\n"
  "consumption K AH0 N S AH1 M P SH AH0 N\n"
  "contagious K AH0 N T EY1 JH AH0 S\n"
  "contain K AH0 N T EY1 N\n"
  "contained K AH0 N T EY1 N D\n"
  "container K AH0 N T EY1 N ER0\n"
  "containers K AH0 N T EY1 N ER0 Z\n"
  "containing K AH0 N T EY1 N IH0 NG\n"
  "containment K AH0 N T EY1 N M AH0 N T\n"
  "contains K AH0 N T EY1 N Z\n"
  "contaminated K AH0 N T AE1 M AH0 N EY2 T IH0 D\n"
  "contamination K AH0 N T AE2 M AH0 N EY1 SH AH0 N\n"
  "contemplate K AA1 N T AH0 M P L EY2 T\n"
  "contemplated K AA1 N T AH0 M P L EY2 T IH0 D\n"
  "contemplating K AA1 N T AH0 M P L EY2 T IH0 NG\n"
  "contemporaries K AH0 N T EH1 M P ER0 EH2 R IY0 Z\n"
  "contemporary K AH0 N T EH1 M P ER0 EH2 R IY0\n"
  "contempt K AH0 N T EH1 M P T\n"
  "contend K AH0 N T EH1 N D\n"
  "contender K AH0 N T EH1 N D ER0\n"
  "contenders K AH0 N T EH1 N D ER0 Z\n"
  "contention K AH0 N T EH1 N SH AH0 N\n"
  "contentious K AH0 N T EH1 N SH AH0 S\n"
  "contestant K AH0 N T EH1 S T AH0 N T\n"
  "contestants K AH0 N T EH1 S T AH0 N T S\n"
  "contested K AH0 N T EH1 S T AH0 D\n"
  "continent K AA1 N T AH0 N AH0 N T\n"
  "continental K AA2 N T AH0 N EH1 N T AH0 L\n"
  "continents K AA1 N T AH0 N AH0 N T S\n"
  "contingency K AH0 N T IH1 N JH AH0 N S IY0\n"
  "contingent K AH0 N T IH1 N JH AH0 N T\n"
  "continual K AH0 N T IH1 N Y UW0 AH0 L\n"
  "continually K AH0 N T IH1 N Y UW0 AH0 L IY0\n"
  "continuation K AH0 N T IH2 N Y UW0 EY1 SH AH0 N\n"
  "continue K AH0 N T IH1 N Y UW0\n"
  "continued K AH0 N T IH1 N Y UW0 D\n"
  "continues K AH0 N T IH1 N Y UW0 Z\n"
  "continuing K AH0 N T IH1 N Y UW0 IH0 NG\n"
  "continuity K AA2 N T AH0 N UW1 AH0 T IY0\n"
  "continuous K AH0 N T IH1 N Y UW0 AH0 S\n"
  "continuously K AH0 N T IH1 N Y UW0 AH0 S L IY0\n"
  "continuum K AH0 N T IH1 N Y UW0 AH0 M\n"
  "contour K AA1 N T UH2 R\n"
  "contra K AA1 N T R AH0\n"
  "contraception K AA2 N T R AH0 S EH1 P SH AH0 N\n"
  "contracted K AA1 N T R AE0 K T AH0 D\n"
  "contraction K AH0 N T R AE1 K SH AH0 N\n"
  "contractual K AH0 N T R AE1 K CH UW0 AH0 L\n"
  "contradict K AA2 N T R AH0 D IH1 K T\n"
  "contradiction K AA2 N T R AH0 D IH1 K SH AH0 N\n"
  "contradictions K AA2 N T R AH0 D IH1 K SH AH0 N Z\n"
  "contradictory K AA2 N T R AH0 D IH1 K T ER0 IY0\n"
  "contrary K AA1 N T R EH0 R IY0\n"
  "contrasting K AH0 N T R AE1 S T IH0 NG\n"
  "contribute K AH0 N T R IH1 B Y UW0 T\n"
  "contributed K AH0 N T R IH1 B Y UW0 T IH0 D\n"
  "contributes K AH0 N T R IH1 B Y UW0 T S\n"
  "contributing K AH0 N T R IH1 B Y UW0 T IH0 NG\n"
  "contribution K AA2 N T R AH0 B Y UW1 SH AH0 N\n"
  "contributions K AA2 N T R AH0 B Y UW1 SH AH0 N Z\n"
  "contributor K AH0 N T R IH1 B Y AH0 T ER0\n"
  "contributors K AH0 N T R IH1 B Y AH0 T ER0 Z\n"
  "control K AH0 N T R OW1 L\n"
  "controlled K AH0 N T R OW1 L D\n"
  "controller K AH0 N T R OW1 L ER0\n"
  "controllers K AH0 N T R OW1 L ER0 Z\n"
  "controlling K AH0 N T R OW1 L IH0 NG\n"
  "controls K AH0 N T R OW1 L Z\n"
  "controversial K AA2 N T R AH0 V ER1 SH AH0 L\n"
  "controversies K AA1 N T R AH0 V ER2 S IY0 Z\n"
  "controversy K AA1 N T R AH0 V ER2 S IY0\n"
  "convened K AH0 N V IY1 N D\n"
  "convenience K AH0 N V IY1 N Y AH0 N S\n"
  "convenient K AH0 N V IY1 N Y AH0 N T\n"
  "conveniently K AH0 N V IY1 N Y AH0 N T L IY0\n"
  "convention K AH0 N V EH1 N SH AH0 N\n"
  "conventional K AH0 N V EH1 N SH AH0 N AH0 L\n"
  "conventions K AH0 N V EH1 N SH AH0 N Z\n"
  "convergence K AH0 N V ER1 JH AH0 N S\n"
  "conversation K AA2 N V ER0 S EY1 SH AH0 N\n"
  "conversations K AA2 N V ER0 S EY1 SH AH0 N Z\n"
  "converse K AA1 N V ER0 S\n"
  "conversely K AA1 N V ER0 S L IY0\n"
  "conversion K AH0 N V ER1 ZH AH0 N\n"
  "conversions K AH0 N V ER1 ZH AH0 N Z\n"
  "convert K AA1 N V ER0 T\n"
  "converted K AH0 N V ER1 T IH0 D\n"
  "converter K AH0 N V ER1 T ER0\n"
  "convertible K AH0 N V ER1 T AH0 B AH0 L\n"
  "converting K AH0 N V ER1 T IH0 NG\n"
  "converts K AA1 N V ER0 T S\n"
  "convey K AH0 N V EY1\n"
  "conveyed K AH0 N V EY1 D\n"
  "conveyor K AH0 N V EY1 ER0\n"
  "convicted K AH0 N V IH1 K T AH0 D\n"
  "conviction K AH0 N V IH1 K SH AH0 N\n"
  "convictions K AH0 N V IH1 K SH AH0 N Z\n"
  "convince K AH0 N V IH1 N S\n"
  "convinced K AH0 N V IH1 N S T\n"
  "convincing K AH0 N V IH1 N S IH0 NG\n"
  "cookies K UH1 K IY0 Z\n"
  "coolest K UW1 L AH0 S T\n"
  "cooperate K OW0 AA1 P ER0 EY2 T\n"
  "cooperating K OW0 AA1 P ER0 EY2 T IH0 NG\n"
  "cooperation K OW0 AA2 P ER0 EY1 SH AH0 N\n"
  "cooperative K OW0 AA1 P ER0 EY2 T IH0 V\n"
  "coordinate K OW0 AO1 R D AH0 N AH0 T\n"
  "coordinated K OW0 AO1 R D AH0 N EY0 T IH0 D\n"
  "coordinates K OW0 AO1 R D AH0 N AH0 T S\n"
  "coordinating K OW0 AO1 R D AH0 N EY2 T IH0 NG\n"
  "coordination K OW0 AO2 R D AH0 N EY1 SH AH0 N\n"
  "coordinator K OW0 AO1 R D AH0 N EY2 T ER0\n"
  "copenhagen K OW1 P AH0 N HH EY2 G AH0 N\n"
  "copied K AA1 P IY0 D\n"
  "copies K AA1 P IY0 Z\n"
  "copy K AA1 P IY0\n"
  "copyright K AA1 P IY0 R AY2 T\n"
  "cora K AO1 R AH0\n"
  "corinthians K ER0 IH1 N TH IY0 AH0 N Z\n"
  "cornelius K AO0 R N IY1 L Y AH0 S\n"
  "corona K ER0 OW1 N AH0\n"
  "coronary K AO1 R AH0 N EH2 R IY0\n"
  "coronation K AO2 R AH0 N EY1 SH AH0 N\n"
  "coroner K AO1 R AH0 N ER0\n"
  "corporal K AO1 R P ER0 AH0 L\n"
  "corporate K AO1 R P ER0 AH0 T\n"
  "corporation K AO2 R P ER0 EY1 SH AH0 N\n"
  "corporations K AO2 R P ER0 EY1 SH AH0 N Z\n"
  "corps K AO1 R\n"
  "correct K ER0 EH1 K T\n"
  "corrected K ER0 EH1 K T AH0 D\n"
  "correcting K ER0 EH1 K T IH0 NG\n"
  "correction K ER0 EH1 K SH AH0 N\n"
  "correctional K ER0 EH1 K SH AH0 N AH0 L\n"
  "corrections K ER0 EH1 K SH AH0 N Z\n"
  "corrective K ER0 EH1 K T IH0 V\n"
  "correctly K ER0 EH1 K T L IY0\n"
  "correctness K ER0 EH1 K T N AH0 S\n"
  "correlated K AO1 R AH0 L EY2 T AH0 D\n"
  "correlation K AO2 R AH0 L EY1 SH AH0 N\n"
  "correspond K AO2 R AH0 S P AA1 N D\n"
  "correspondence K AO2 R AH0 S P AA1 N D AH0 N S\n"
  "correspondent K AO2 R AH0 S P AA1 N D AH0 N T\n"
  "correspondents K AO2 R AH0 S P AA1 N D AH0 N T S\n"
  "corresponding K AO2 R AH0 S P AA1 N D IH0 NG\n"
  "corresponds K AO2 R AH0 S P AA1 N D Z\n"
  "corrosion K ER0 OW1 ZH AH0 N\n"
  "corrupt K ER0 AH1 P T\n"
  "corrupted K ER0 AH1 P T IH0 D\n"
  "corruption K ER0 AH1 P SH AH0 N\n"
  "cos K AO1 S\n"
  "cosmopolitan K AA2 Z M AH0 P AA1 L AH0 T AH0 N\n"
  "cosmos K AA1 Z M OW0 S\n"
  "cost K AA1 S T\n"
  "costa K AO1 S T AA0\n"
  "costco K AO1 S T K OW0\n"
  "costello K AO2 S T EH1 L OW0\n"
  "costing K AO1 S T IH0 NG\n"
  "cosy K OW1 Z IY0\n"
  "cougar K UW1 G ER0\n"
  "cough K AA1 F\n"
  "coughing K AA1 F IH0 NG\n"
  "council K AW1 N S AH0 L\n"
  "councils K AW1 N S AH0 L Z\n"
  "counsel K AW1 N S AH0 L\n"
  "counseling K AW1 N S AH0 L IH0 NG\n"
  "counsellor K AW1 N S AH0 L ER0\n"
  "counselor K AW1 N S AH0 L ER0\n"
  "counselors K AW1 N S AH0 L ER0 Z\n"
  "countdown K AW1 N T D AW2 N\n"
  "countered K AW1 N T ER0 D\n"
  "counterfeit K AW1 N T ER0 F IH2 T\n"
  "countess K AW1 N T AH0 S\n"
  "counties K AW1 N T IY0 Z\n"
  "countless K AW1 N T L AH0 S\n"
  "countries K AH1 N T R IY0 Z\n"
  "country K AH1 N T R IY0\n"
  "countryside K AH1 N T R IY0 S AY2 D\n"
  "coup K UW1\n"
  "coupling K AH1 P L IH0 NG\n"
  "coupon K UW1 P AO2 N\n"
  "coupons K UW1 P AO2 N Z\n"
  "courage K ER1 AH0 JH\n"
  "courageous K ER0 EY1 JH AH0 S\n"
  "courier K ER1 IY0 ER0\n"
  "courtesy K ER1 T AH0 S IY0\n"
  "courthouse K AO1 R T HH AW2 S\n"
  "courtyard K AO1 R T Y AA2 R D\n"
  "cousin K AH1 Z AH0 N\n"
  "cousins K AH1 Z AH0 N Z\n"
  "couture K UW0 T UH1 R\n"
  "cove K OW1 V\n"
  "covenant K AH1 V AH0 N AH0 N T\n"
  "coventry K AH1 V AH0 N T R IY0\n"
  "covered K AH1 V ER0 D\n"
  "covering K AH1 V ER0 IH0 NG\n"
  "covert K OW1 V ER0 T\n"
  "coveted K AH1 V AH0 T IH0 D\n"
  "cow K AW1\n"
  "coward K AW1 ER0 D\n"
  "cowardly K AW1 ER0 D L IY0\n"
  "cowards K AW1 ER0 D Z\n"
  "cowboy K AW1 B OY2\n"
  "cowboys K AW1 B OY2 Z\n"
  "coworker K OW1 W ER1 K ER0\n"
  "coworkers K OW1 W ER1 K ER0 Z\n"
  "cows K AW1 Z\n"
  "coyote K AY0 OW1 T IY0\n"
  "coyotes K AY0 OW1 T IY0 S\n"
  "cozy K OW1 Z IY0\n"
  "cps S IY1 P IY2 EH1 S\n"
  "cpu S IY2 P IY2 Y UW1\n"
  "crackdown K R AE1 K D AW2 N\n"
  "cradle K R EY1 D AH0 L\n"
  "craigslist K R EY1 G Z L IH2 S T\n"
  "cravings K R EY1 V IH0 NG Z\n"
  "crawford K R AO1 F ER0 D\n"
  "crawled K R AO1 L D\n"
  "crawling K R AO1 L IH0 NG\n"
  "crease K R IY1 S\n"
  "create K R IY0 EY1 T\n"
  "created K R IY0 EY1 T AH0 D\n"
  "creates K R IY0 EY1 T S\n"
  "creating K R IY0 EY1 T IH0 NG\n"
  "creation K R IY0 EY1 SH AH0 N\n"
  "creations K R IY0 EY1 SH AH0 N Z\n"
  "creative K R IY0 EY1 T IH0 V\n"
  "creativity K R IY2 EY0 T IH1 V AH0 T IY0\n"
  "creator K R IY0 EY1 T ER0\n"
  "creators K R IY0 EY1 T ER0 Z\n"
  "credentials K R AH0 D EH1 N SH AH0 L Z\n"
  "credibility K R EH2 D AH0 B IH1 L IH0 T IY0\n"
  "credible K R EH1 D AH0 B AH0 L\n"
  "crescent K R EH1 S AH0 N T\n"
  "cricket K R IH1 K AH0 T\n"
  "crimea K R AY0 M IY1 AH0\n"
  "criminal K R IH1 M AH0 N AH0 L\n"
  "criminals K R IH1 M AH0 N AH0 L Z\n"
  "crimson K R IH1 M Z AH0 N\n"
  "cringe K R IH1 N JH\n"
  "crises K R AY1 S IY0 Z\n"
  "crisis K R AY1 S AH0 S\n"
  "cristiano K R IY0 S T IY0 AA1 N OW0\n"
  "cristina K R IH0 S T IY1 N AH0\n"
  "criteria K R AY0 T IH1 R IY0 AH0\n"
  "criterion K R AY0 T IH1 R IY0 AH0 N\n"
  "critic K R IH1 T IH0 K\n"
  "criticism K R IH1 T IH0 S IH2 Z AH0 M\n"
  "criticisms K R IH1 T IH0 S IH2 Z AH0 M Z\n"
  "criticized K R IH1 T AH0 S AY2 Z D\n"
  "critics K R IH1 T IH0 K S\n"
  "croatia K R OW0 EY1 SH AH0\n"
  "croatian K R OW0 EY1 SH AH0 N\n"
  "crochet K R OW0 SH EY1\n"
  "crocodile K R AA1 K AH0 D AY2 L\n"
  "cromwell K R AA1 M W AH0 L\n"
  "crooked K R UH1 K AH0 D\n"
  "crosby K R AO1 Z B IY0\n"
  "crossed K R AO1 S T\n"
  "crosses K R AO1 S IH0 Z\n"
  "crossing K R AO1 S IH0 NG\n"
  "crossings K R AO1 S IH0 NG Z\n"
  "crossover K R AO1 S OW2 V ER0\n"
  "crossroads K R AO1 S R OW2 D Z\n"
  "crowd K R AW1 D\n"
  "crowded K R AW1 D AH0 D\n"
  "crowds K R AW1 D Z\n"
  "crowley K R AW1 L IY0\n"
  "crown K R AW1 N\n"
  "crowned K R AW1 N D\n"
  "crowns K R AW1 N Z\n"
  "crucified K R UW1 S AH0 F AY2 D\n"
  "cruel K R UW1 AH0 L\n"
  "cruelty K R UW1 L T IY0\n"
  "cruise K R UW1 Z\n"
  "cruiser K R UW1 Z ER0\n"
  "cruisers K R UW1 Z ER0 Z\n"
  "cruises K R UW1 Z IH0 Z\n"
  "cruising K R UW1 Z IH0 NG\n"
  "crumbs K R AH1 M Z\n"
  "crusade K R UW0 S EY1 D\n"
  "crusaders K R UW0 S EY1 D ER0 Z\n"
  "cruz K R UW1 Z\n"
  "crypto K R IH1 P T OW0\n"
  "crystal K R IH1 S T AH0 L\n"
  "crystals K R IH1 S T AH0 L Z\n"
  "csi S IY1 EH2 S AY1\n"
  "ct K AO1 R T\n"
  "cuba K Y UW1 B AH0\n"
  "cuban K Y UW1 B AH0 N\n"
  "cue K Y UW1\n"
  "cuisine K W IH0 Z IY1 N\n"
  "culinary K Y UW1 L IH0 N EH2 R IY0\n"
  "cullen K AH1 L AH0 N\n"
  "culminating K AH1 L M AH0 N EY2 T IH0 NG\n"
  "culmination K AH2 L M AH0 N EY1 SH AH0 N\n"
  "cultivate K AH1 L T AH0 V EY2 T\n"
  "cultivated K AH1 L T AH0 V EY2 T IH0 D\n"
  "cultivation K AH2 L T IH0 V EY1 SH AH0 N\n"
  "cumberland K AH1 M B ER0 L AH0 N D\n"
  "cumulative K Y UW1 M Y AH0 L AH0 T IH0 V\n"
  "cuomo K W OW1 M OW0\n"
  "cupboard K AH1 B ER0 D\n"
  "curator K Y UH0 R EY1 T ER0\n"
  "curfew K ER1 F Y UW0\n"
  "curiosity K Y UH2 R IY0 AA1 S AH0 T IY0\n"
  "curious K Y UH1 R IY0 AH0 S\n"
  "curled K ER1 L D\n"
  "curling K ER1 L IH0 NG\n"
  "currencies K ER1 AH0 N S IY0 Z\n"
  "currency K ER1 AH0 N S IY0\n"
  "current K ER1 AH0 N T\n"
  "currently K ER1 AH0 N T L IY0\n"
  "currents K ER1 AH0 N T S\n"
  "curriculum K ER0 IH1 K Y AH0 L AH0 M\n"
  "curtain K ER1 T AH0 N\n"
  "curtains K ER1 T AH0 N Z\n"
  "cushion K UH1 SH AH0 N\n"
  "custody K AH1 S T AH0 D IY0\n"
  "customary K AH1 S T AH0 M EH2 R IY0\n"
  "customer K AH1 S T AH0 M ER0\n"
  "cutest K Y UW1 T IH0 S T\n"
  "cutler K AH1 T L ER0\n"
  "cv S IY2 V IY1\n"
  "cycle S AY1 K AH0 L\n"
  "cycles S AY1 K AH0 L Z\n"
  "cycling S AY1 K AH0 L IH0 NG\n"
  "cyclist S AY1 K AH0 L IH0 S T\n"
  "cyclists S AY1 K AH0 L IH0 S T S\n"
  "cylinder S IH1 L AH0 N D ER0\n"
  "cylinders S IH1 L AH0 N D ER0 Z\n"
  "cylindrical S AH0 L IH1 N D R IH0 K AH0 L\n"
  "cynthia S IH1 N TH IY0 AH0\n"
  "cypress S AY1 P R AH0 S\n"
  "cyprus S AY1 P R AH0 S\n"
  "cyril S IH1 R AH0 L\n"
  "czech CH EH1 K\n"
  "czechoslovakia CH EH2 K AH0 S L OW0 V AA1 K IY0 AH0\n"
  "d D IY1\n"
  "da D AA1\n"
  "dae D EY1\n"
  "dai D AY1\n"
  "daisy D EY1 Z IY0\n"
  "dakota D AH0 K OW1 T AH0\n"
  "dallas D AE1 L AH0 S\n"
  "damaging D AE1 M IH0 JH IH0 NG\n"
  "damascus D AH0 M AE1 S K AH0 S\n"
  "damian D EY1 M IY0 AH0 N\n"
  "damien D EY1 M IY0 AH0 N\n"
  "damn D AE1 M\n"
  "damned D AE1 M D\n"
  "damon D EY1 M AH0 N\n"
  "dana D EY1 N AH0\n"
  "dani D AA1 N IY0\n"
  "daniel D AE1 N Y AH0 L\n"
  "danielle D AE2 N IY0 EH1 L\n"
  "daniels D AE1 N Y AH0 L Z\n"
  "danish D EY1 N IH0 SH\n"
  "dante D AA1 N T EY0\n"
  "daphne D AE1 F N IY0\n"
  "daredevil D EH1 R D EH2 V AH0 L\n"
  "darius D ER0 AY1 AH0 S\n"
  "darkest D AA1 R K AH0 S T\n"
  "darkness D AA1 R K N AH0 S\n"
  "darling D AA1 R L IH0 NG\n"
  "darren D AA1 R AH0 N\n"
  "darryl D EH1 R AH0 L\n"
  "dartmouth D AA1 R T M AH0 TH\n"
  "daryl D EH1 R AH0 L\n"
  "das D AE1 S\n"
  "dashboard D AE1 SH B AO2 R D\n"
  "data D EY1 T AH0\n"
  "database D EY1 T AH0 B EY2 S\n"
  "databases D EY1 T AH0 B EY2 S IH0 Z\n"
  "davenport D AE1 V AH0 N P AO2 R T\n"
  "davey D EY1 V IY0\n"
  "david D EY1 V IH0 D\n"
  "davidson D EY1 V IH0 D S AH0 N\n"
  "davies D EY1 V IY0 Z\n"
  "davis D EY1 V AH0 S\n"
  "days D EY1 Z\n"
  "daytime D EY1 T AY2 M\n"
  "daytona D EY0 T OW1 N AH0\n"
  "dc D IY2 S IY1\n"
  "deacon D IY1 K AH0 N\n"
  "deadliest D EH1 D L IY0 AH0 S T\n"
  "deadline D EH1 D L AY2 N\n"
  "deadlines D EH1 D L AY2 N Z\n"
  "deaf D EH1 F\n"
  "dealer D IY1 L ER0\n"
  "dealers D IY1 L ER0 Z\n"
  "dealership D IY1 L ER0 SH IH2 P\n"
  "dealt D EH1 L T\n"
  "dear D IH1 R\n"
  "dearest D IH1 R AH0 S T\n"
  "dearly D IH1 R L IY0\n"
  "death D EH1 TH\n"
  "deaths D EH1 TH S\n"
  "debate D AH0 B EY1 T\n"
  "debated D AH0 B EY1 T IH0 D\n"
  "debates D AH0 B EY1 T S\n"
  "debating D AH0 B EY1 T IH0 NG\n"
  "debit D EH1 B IH0 T\n"
  "deborah D EH1 B ER0 AH0\n"
  "debra D EH1 B R AH0\n"
  "debris D AH0 B R IY1\n"
  "debt D EH1 T\n"
  "debts D EH1 T S\n"
  "debut D EY0 B Y UW1\n"
  "debuted D EY0 B Y UW1 D\n"
  "debuts D EY1 B Y UW0 Z\n"
  "decade D EH0 K EY1 D\n"
  "decades D EH0 K EY1 D Z\n"
  "deceased D IH0 S IY1 S T\n"
  "decency D IY1 S AH0 N S IY0\n"
  "decent D IY1 S AH0 N T\n"
  "decentralized D IH0 S EH1 N T R AH0 L AY2 Z D\n"
  "decidedly D IH2 S AY1 D AH0 D L IY0\n"
  "decimal D EH1 S AH0 M AH0 L\n"
  "decisive D IH0 S AY1 S IH0 V\n"
  "decker D EH1 K ER0\n"
  "declaration D EH2 K L ER0 EY1 SH AH0 N\n"
  "declare D IH0 K L EH1 R\n"
  "declared D IH0 K L EH1 R D\n"
  "declares D IH0 K L EH1 R Z\n"
  "declaring D IH0 K L EH1 R IH0 NG\n"
  "decline D IH0 K L AY1 N\n"
  "declined D IH0 K L AY1 N D\n"
  "declines D IH0 K L AY1 N Z\n"
  "declining D IH0 K L AY1 N IH0 NG\n"
  "deco D EH1 K OW0\n"
  "decomposition D IY2 K AH0 M P OW0 Z IH1 SH AH0 N\n"
  "decor D IH0 K AO1 R\n"
  "decorate D EH1 K ER0 EY2 T\n"
  "decorated D EH1 K ER0 EY2 T IH0 D\n"
  "decorating D EH1 K ER0 EY2 T IH0 NG\n"
  "decoration D EH2 K ER0 EY1 SH AH0 N\n"
  "decorations D EH2 K ER0 EY1 SH AH0 N Z\n"
  "decorative D EH1 K R AH0 T IH0 V\n"
  "decrease D IH0 K R IY1 S\n"
  "decreased D IH0 K R IY1 S T\n"
  "decreases D IH0 K R IY1 S AH0 Z\n"
  "decreasing D IH0 K R IY1 S IH0 NG\n"
  "decree D IH0 K R IY1\n"
  "dedicate D EH1 D AH0 K EY2 T\n"
  "dedicated D EH1 D AH0 K EY0 T AH0 D\n"
  "dedication D EH2 D AH0 K EY1 SH AH0 N\n"
  "deductible D IH0 D AH1 K T AH0 B AH0 L\n"
  "deduction D IH0 D AH1 K SH AH0 N\n"
  "dee D IY1\n"
  "deeper D IY1 P ER0\n"
  "deepest D IY1 P AH0 S T\n"
  "deer D IH1 R\n"
  "defamation D EH2 F AH0 M EY1 SH AH0 N\n"
  "defendant D IH0 F EH1 N D AH0 N T\n"
  "defendants D IH0 F EH1 N D AH0 N T S\n"
  "defiance D IH0 F AY1 AH0 N S\n"
  "deficiencies D IH0 F IH1 SH AH0 N S IY0 Z\n"
  "deficiency D IH0 F IH1 SH AH0 N S IY0\n"
  "deficient D IH0 F IH1 SH AH0 N T\n"
  "deficit D EH1 F AH0 S AH0 T\n"
  "deficits D EH1 F IH0 S IH0 T S\n"
  "define D IH0 F AY1 N\n"
  "defined D IH0 F AY1 N D\n"
  "defines D IH0 F AY1 N Z\n"
  "defining D IH0 F AY1 N IH0 NG\n"
  "definite D EH1 F AH0 N AH0 T\n"
  "definitely D EH1 F AH0 N AH0 T L IY0\n"
  "definition D EH2 F AH0 N IH1 SH AH0 N\n"
  "definitions D EH2 F AH0 N IH1 SH AH0 N Z\n"
  "defunct D IH0 F AH1 NG K T\n"
  "defy D IH0 F AY1\n"
  "degradation D EH2 G R AH0 D EY1 SH AH0 N\n"
  "degrade D IH0 G R EY1 D\n"
  "degraded D IH0 G R EY1 D AH0 D\n"
  "degrading D IH0 G R EY1 D IH0 NG\n"
  "degree D IH0 G R IY1\n"
  "degrees D IH0 G R IY1 Z\n"
  "dehydrated D IH0 HH AY1 D R EY0 T AH0 D\n"
  "dehydration D IY2 HH AY0 D R EY1 SH AH0 N\n"
  "deity D IY1 AH0 T IY0\n"
  "delaware D EH1 L AH0 W EH2 R\n"
  "delayed D IH0 L EY1 D\n"
  "delays D IH0 L EY1 Z\n"
  "delegate D EH1 L AH0 G EY2 T\n"
  "delegates D EH1 L AH0 G EY2 T S\n"
  "delegation D EH2 L AH0 G EY1 SH AH0 N\n"
  "deleted D IH0 L IY1 T AH0 D\n"
  "delhi D EH1 L IY0\n"
  "deli D EH1 L IY0\n"
  "deliberately D IH0 L IH1 B ER0 AH0 T L IY0\n"
  "delicate D EH1 L AH0 K AH0 T\n"
  "delightful D IH0 L AY1 T F AH0 L\n"
  "delivered D IH0 L IH1 V ER0 D\n"
  "deliveries D IH0 L IH1 V ER0 IY0 Z\n"
  "delivering D IH0 L IH1 V ER0 IH0 NG\n"
  "della D EH1 L AH0\n"
  "delta D EH1 L T AH0\n"
  "deluxe D AH0 L AH1 K S\n"
  "dementia D IH0 M EH1 N SH IY0 AH0\n"
  "demi D EH1 M IY0\n"
  "demo D EH1 M OW0\n"
  "democracies D IH0 M AA1 K R AH0 S IY0 Z\n"
  "democracy D IH0 M AA1 K R AH0 S IY0\n"
  "democrat D EH1 M AH0 K R AE2 T\n"
  "democratic D EH2 M AH0 K R AE1 T IH0 K\n"
  "democrats D EH1 M AH0 K R AE2 T S\n"
  "demographic D EH2 M AH0 G R AE1 F IH0 K\n"
  "demographics D EH2 M AH0 G R AE1 F IH0 K S\n"
  "demolition D EH2 M AH0 L IH1 SH AH0 N\n"
  "demon D IY1 M AH0 N\n"
  "demonic D IH0 M AA1 N IH0 K\n"
  "demons D IY1 M AH0 N Z\n"
  "demonstrate D EH1 M AH0 N S T R EY2 T\n"
  "demonstrated D EH1 M AH0 N S T R EY2 T IH0 D\n"
  "demonstrates D EH1 M AH0 N S T R EY2 T S\n"
  "demonstrating D EH1 M AH0 N S T R EY2 T IH0 NG\n"
  "demonstration D EH2 M AH0 N S T R EY1 SH AH0 N\n"
  "demonstrations D EH2 M AH0 N S T R EY1 SH AH0 N Z\n"
  "demonstrators D EH1 M AH0 N S T R EY2 T ER0 Z\n"
  "demos D EH1 M OW2 Z\n"
  "denial D IH0 N AY1 AH0 L\n"
  "denies D IH0 N AY1 Z\n"
  "denim D EH1 N AH0 M\n"
  "denis D EH1 N IH0 S\n"
  "denise D IH0 N IY1 S\n"
  "denomination D IH0 N AO2 M AH0 N EY1 SH AH0 N\n"
  "denominations D IH0 N AO2 M AH0 N EY1 SH AH0 N Z\n"
  "dental D EH1 N T AH0 L\n"
  "denton D EH1 N T AH0 N\n"
  "denver D EH1 N V ER0\n"
  "deny D IH0 N AY1\n"
  "denying D IH0 N AY1 IH0 NG\n"
  "department D IH0 P AA1 R T M AH0 N T\n"
  "departments D IH0 P AA1 R T M AH0 N T S\n"
  "dependence D IH0 P EH1 N D AH0 N S\n"
  "dependency D IH0 P EH1 N D AH0 N S IY0\n"
  "dependent D IH0 P EH1 N D AH0 N T\n"
  "depleted D IH0 P L IY1 T IH0 D\n"
  "deploy D IH0 P L OY1\n"
  "deployed D IH0 P L OY1 D\n"
  "deploying D IH0 P L OY1 IH0 NG\n"
  "deployment D IH0 P L OY1 M AH0 N T\n"
  "deportation D IY2 P AO0 R T EY1 SH AH0 N\n"
  "deported D IH0 P AO1 R T AH0 D\n"
  "deposit D AH0 P AA1 Z IH0 T\n"
  "deposited D AH0 P AA1 Z IH0 T IH0 D\n"
  "deposition D EH2 P AH0 Z IH1 SH AH0 N\n"
  "deposits D AH0 P AA1 Z IH0 T S\n"
  "depot D IY1 P OW0\n"
  "depreciation D IH0 P R IY2 SH IY0 EY1 SH AH0 N\n"
  "depressed D IH0 P R EH1 S T\n"
  "depressing D IH0 P R EH1 S IH0 NG\n"
  "depression D IH0 P R EH1 SH AH0 N\n"
  "depressive D IH0 P R EH1 S IH0 V\n"
  "deprivation D EH2 P R AH0 V EY1 SH AH0 N\n"
  "deprived D IH0 P R AY1 V D\n"
  "deputies D EH1 P Y AH0 T IY0 Z\n"
  "deputy D EH1 P Y AH0 T IY0\n"
  "derby D ER1 B IY0\n"
  "derbyshire D ER1 B IY0 SH ER2\n"
  "derek D EH1 R IH0 K\n"
  "derivative D ER0 IH1 V AH0 T IH0 V\n"
  "derivatives D ER0 IH1 V AH0 T IH0 V Z\n"
  "derive D ER0 AY1 V\n"
  "derived D ER0 AY1 V D\n"
  "derives D ER0 AY1 V Z\n"
  "derrick D EH1 R IH0 K\n"
  "des D EH1 S\n"
  "descend D IH0 S EH1 N D\n"
  "descendant D IH0 S EH1 N D AH0 N T\n"
  "descendants D IH0 S EH1 N D AH0 N T S\n"
  "descended D IH0 S EH1 N D AH0 D\n"
  "descending D IH0 S EH1 N D IH0 NG\n"
  "descent D IH0 S EH1 N T\n"
  "describe D IH0 S K R AY1 B\n"
  "described D IH0 S K R AY1 B D\n"
  "describes D IH0 S K R AY1 B Z\n"
  "describing D IH0 S K R AY1 B IH0 NG\n"
  "description D IH0 S K R IH1 P SH AH0 N\n"
  "descriptions D IH0 S K R IH1 P SH AH0 N Z\n"
  "descriptive D IH0 S K R IH1 P T IH0 V\n"
  "designate D EH1 Z AH0 G N EY2 T\n"
  "designated D EH1 Z IH0 G N EY2 T IH0 D\n"
  "designation D EH2 Z AH0 G N EY1 SH AH0 N\n"
  "designers D IH0 Z AY1 N ER0 Z\n"
  "desire D IH0 Z AY1 ER0\n"
  "desired D IH0 Z AY1 ER0 D\n"
  "desires D IH0 Z AY1 ER0 Z\n"
  "desmond D EH1 Z M AH0 N D\n"
  "despair D IH0 S P EH1 R\n"
  "desperate D EH1 S P R IH0 T\n"
  "desperately D EH1 S P ER0 AH0 T L IY0\n"
  "desperation D EH2 S P ER0 EY1 SH AH0 N\n"
  "despicable D IH0 S P IH1 K AH0 B AH0 L\n"
  "despise D IH0 S P AY1 Z\n"
  "despite D IH0 S P AY1 T\n"
  "dessert D IH0 Z ER1 T\n"
  "desserts D IH0 Z ER1 T S\n"
  "destinations D EH2 S T AH0 N EY1 SH AH0 N Z\n"
  "destiny D EH1 S T AH0 N IY0\n"
  "destroy D IH0 S T R OY1\n"
  "destroyed D IH0 S T R OY1 D\n"
  "destroyer D IH0 S T R OY1 ER0\n"
  "destroying D IH0 S T R OY1 IH0 NG\n"
  "destroys D IH0 S T R OY1 Z\n"
  "destruction D IH0 S T R AH1 K SH AH0 N\n"
  "destructive D IH0 S T R AH1 K T IH0 V\n"
  "detachment D IH0 T AE1 CH M AH0 N T\n"
  "detainees D IH0 T EY2 N IY1 Z\n"
  "deteriorated D IH0 T IH1 R IY0 ER0 EY2 T IH0 D\n"
  "deteriorating D IH0 T IH1 R IY0 ER0 EY2 T IH0 NG\n"
  "deterioration D IH0 T IH1 R IY0 ER0 EY2 SH AH0 N\n"
  "determination D IH0 T ER2 M AH0 N EY1 SH AH0 N\n"
  "determine D AH0 T ER1 M AH0 N\n"
  "determined D IH0 T ER1 M AH0 N D\n"
  "determines D AH0 T ER1 M AH0 N Z\n"
  "determining D IH0 T ER1 M AH0 N IH0 NG\n"
  "deterrent D IH0 T ER1 R AH0 N T\n"
  "detox D IY1 T AA2 K S\n"
  "detriment D EH1 T R AH0 M AH0 N T\n"
  "detrimental D EH2 T R AH0 M EH1 N T AH0 L\n"
  "detroit D IH0 T R OY1 T\n"
  "deutsche D OY1 CH\n"
  "devastated D EH1 V AH0 S T EY2 T IH0 D\n"
  "devastating D EH1 V AH0 S T EY2 T IH0 NG\n"
  "devastation D EH2 V AH0 S T EY1 SH AH0 N\n"
  "develop D IH0 V EH1 L AH0 P\n"
  "developed D IH0 V EH1 L AH0 P T\n"
  "developer D IH0 V EH1 L AH0 P ER0\n"
  "developers D IH0 V EH1 L AH0 P ER0 Z\n"
  "developing D IH0 V EH1 L AH0 P IH0 NG\n"
  "development D IH0 V EH1 L AH0 P M AH0 N T\n"
  "developmental D IH0 V EH2 L AH0 P M EH1 N T AH0 L\n"
  "developments D IH0 V EH1 L AH0 P M AH0 N T S\n"
  "develops D IH0 V EH1 L AH0 P S\n"
  "deviation D IY2 V IY0 EY1 SH AH0 N\n"
  "device D IH0 V AY1 S\n"
  "devices D IH0 V AY1 S AH0 Z\n"
  "devil D EH1 V AH0 L\n"
  "devils D EH1 V AH0 L Z\n"
  "devin D EH1 V IH0 N\n"
  "devised D IH0 V AY1 Z D\n"
  "devon D EH1 V AH0 N\n"
  "dewey D UW1 IY0\n"
  "dexter D EH1 K S T ER0\n"
  "dhabi D AA1 B IY0\n"
  "dharma D AA1 R M AH0\n"
  "di D IY1\n"
  "dia D IY1 AH0\n"
  "diabetes D AY2 AH0 B IY1 T IY0 Z\n"
  "diabetic D AY2 AH0 B EH1 T IH0 K\n"
  "diablo D AY2 AE1 B L OW0\n"
  "diagnose D AY2 AH0 G N OW1 S\n"
  "diagnosed D AY2 AH0 G N OW1 S T\n"
  "diagnosis D AY2 AH0 G N OW1 S AH0 S\n"
  "diagnostic D AY2 AH0 G N AA1 S T IH0 K\n"
  "diagonal D AY0 AE1 G AH0 N AH0 L\n"
  "diagram D AY1 AH0 G R AE2 M\n"
  "diagrams D AY1 AH0 G R AE2 M Z\n"
  "dial D AY1 AH0 L\n"
  "dialect D AY1 AH0 L EH2 K T\n"
  "dialects D AY1 AH0 L EH2 K T S\n"
  "dialog D AY1 AH0 L AO0 G\n"
  "dialogue D AY1 AH0 L AO2 G\n"
  "dialysis D AY0 AE1 L AH0 S AH0 S\n"
  "diameter D AY0 AE1 M AH0 T ER0\n"
  "diamond D AY1 M AH0 N D\n"
  "diamonds D AY1 M AH0 N D Z\n"
  "diana D AY0 AE1 N AH0\n"
  "diane D AY0 AE1 N\n"
  "diaper D AY1 P ER0\n"
  "diapers D AY1 AH0 P ER0 Z\n"
  "diaries D AY1 ER0 IY0 Z\n"
  "diarrhea D AY2 ER0 IY1 AH0\n"
  "diary D AY1 ER0 IY0\n"
  "diaspora D AY0 AE1 S P ER0 AH0\n"
  "diaz D IY1 AE2 Z\n"
  "dickens D IH1 K AH0 N Z\n"
  "dictator D IH0 K T EY1 T ER0\n"
  "dictatorship D IH0 K T EY1 T ER0 SH IH2 P\n"
  "dictionary D IH1 K SH AH0 N EH2 R IY0\n"
  "diego D IY0 EY1 G OW0\n"
  "diesel D IY1 S AH0 L\n"
  "diet D AY1 AH0 T\n"
  "dietary D AY1 AH0 T EH2 R IY0\n"
  "diets D AY1 IH0 T S\n"
  "differed D IH1 F ER0 D\n"
  "difference D IH1 F ER0 AH0 N S\n"
  "differences D IH1 F ER0 AH0 N S IH0 Z\n"
  "different D IH1 F ER0 AH0 N T\n"
  "differentiate D IH2 F ER0 EH1 N SH IY0 EY2 T\n"
  "differentiated D IH2 F ER0 EH1 N SH IY0 EY2 T IH0 D\n"
  "differentiation D IH0 F ER0 EH2 N SH IY0 EY1 SH AH0 N\n"
  "differing D IH1 F ER0 IH0 NG\n"
  "difficult D IH1 F AH0 K AH0 L T\n"
  "difficulties D IH1 F AH0 K AH0 L T IY0 Z\n"
  "difficulty D IH1 F AH0 K AH0 L T IY0\n"
  "digestion D AY0 JH EH1 S CH AH0 N\n"
  "digestive D AY0 JH EH1 S T IH0 V\n"
  "digit D IH1 JH AH0 T\n"
  "digitally D IH1 JH AH0 T AH0 L IY0\n"
  "digits D IH1 JH AH0 T S\n"
  "dignified D IH1 G N AH0 F AY2 D\n"
  "dignity D IH1 G N AH0 T IY0\n"
  "dildo D IH1 L D OW2\n"
  "dilemma D IH0 L EH1 M AH0\n"
  "diligence D IH1 L AH0 JH AH0 N S\n"
  "diluted D AY0 L UW1 T AH0 D\n"
  "dino D IY1 N OW0\n"
  "dinosaur D AY1 N AH0 S AO2 R\n"
  "dinosaurs D AY1 N AH0 S AO2 R Z\n"
  "diocese D AY1 AH0 S IY2 Z\n"
  "dion D AY1 AH0 N\n"
  "dioxide D AY0 AA1 K S AY2 D\n"
  "diploma D IH0 P L OW1 M AA0\n"
  "diplomacy D IH0 P L OW1 M AH0 S IY0\n"
  "diplomatic D IH2 P L AH0 M AE1 T IH0 K\n"
  "direction D ER0 EH1 K SH AH0 N\n"
  "directional D ER0 EH1 K SH AH0 N AH0 L\n"
  "directions D ER0 EH1 K SH AH0 N Z\n"
  "directly D ER0 EH1 K T L IY0\n"
  "directorate D ER0 EH1 K T ER0 AH0 T\n"
  "directory D ER0 EH1 K T ER0 IY0\n"
  "dis D IH1 S\n"
  "disabilities D IH0 S AH0 B IH1 L AH0 T IY0 Z\n"
  "disability D IH2 S AH0 B IH1 L IH0 T IY0\n"
  "disable D IH0 S EY1 B AH0 L\n"
  "disabled D IH0 S EY1 B AH0 L D\n"
  "disadvantage D IH2 S AH0 D V AE1 N T IH0 JH\n"
  "disadvantaged D IH0 S AH0 D V AE1 N T IH0 JH D\n"
  "disadvantages D IH2 S AH0 D V AE1 N T IH0 JH IH0 Z\n"
  "disagree D IH0 S AH0 G R IY1\n"
  "disagreed D IH0 S AH0 G R IY1 D\n"
  "disagreement D IH0 S AH0 G R IY1 M AH0 N T\n"
  "disagreements D IH2 S AH0 G R IY1 M AH0 N T S\n"
  "disagrees D IH0 S AH0 G R IY1 Z\n"
  "disappear D IH2 S AH0 P IH1 R\n"
  "disappearance D IH2 S AH0 P IH1 R AH0 N S\n"
  "disappeared D IH2 S AH0 P IH1 R D\n"
  "disappearing D IH2 S AH0 P IH1 R IH0 NG\n"
  "disappears D IH2 S AH0 P IH1 R Z\n"
  "disappoint D IH2 S AH0 P OY1 N T\n"
  "disappointed D IH2 S AH0 P OY1 N T IH0 D\n"
  "disappointing D IH2 S AH0 P OY1 N T IH0 NG\n"
  "disappointment D IH2 S AH0 P OY1 N T M AH0 N T\n"
  "disapproval D IH0 S AH0 P R UW1 V AH0 L\n"
  "disbelief D IH2 S B IH0 L IY1 F\n"
  "disciple D IH0 S AY1 P AH0 L\n"
  "disciples D IH0 S AY1 P AH0 L Z\n"
  "disciplinary D IH1 S AH0 P L AH0 N EH2 R IY0\n"
  "discipline D IH1 S AH0 P L AH0 N\n"
  "disciplined D IH1 S AH0 P L AH0 N D\n"
  "disciplines D IH1 S AH0 P L AH0 N Z\n"
  "disclosure D IH0 S K L OW1 ZH ER0\n"
  "disclosures D IH0 S K L OW1 ZH ER0 Z\n"
  "discomfort D IH0 S K AH1 M F ER0 T\n"
  "disconnect D IH0 S K AH0 N EH1 K T\n"
  "disconnected D IH2 S K AH0 N EH1 K T IH0 D\n"
  "discontent D IH0 S K AH0 N T EH1 N T\n"
  "discontinued D IH0 S K AH0 N T IH1 N Y UW0 D\n"
  "discourage D IH0 S K ER1 IH0 JH\n"
  "discouraged D IH0 S K ER1 AH0 JH D\n"
  "discovered D IH0 S K AH1 V ER0 D\n"
  "discoveries D IH0 S K AH1 V ER0 IY0 Z\n"
  "discovering D IH0 S K AH1 V ER0 IH0 NG\n"
  "discredit D IH0 S K R EH1 D AH0 T\n"
  "discrepancy D IH0 S K R EH1 P AH0 N S IY0\n"
  "discretionary D IH0 S K R EH1 SH AH0 N EH2 R IY0\n"
  "discriminate D IH0 S K R IH1 M AH0 N EY2 T\n"
  "discrimination D IH0 S K R IH2 M AH0 N EY1 SH AH0 N\n"
  "discriminatory D IH0 S K R IH1 M AH0 N AH0 T AO2 R IY0\n"
  "discussion D IH0 S K AH1 SH AH0 N\n"
  "disgraceful D IH0 S G R EY1 S F AH0 L\n"
  "disguise D IH0 S G AY1 Z\n"
  "disguised D IH0 S G AY1 Z D\n"
  "dishonest D IH0 S AA1 N AH0 S T\n"
  "dislike D IH0 S L AY1 K\n"
  "disliked D IH0 S L AY1 K T\n"
  "dismal D IH1 Z M AH0 L\n"
  "dismantled D IH0 S M AE1 N T AH0 L D\n"
  "dismay D IH0 S M EY1\n"
  "dismiss D IH0 S M IH1 S\n"
  "dismissal D IH0 S M IH1 S AH0 L\n"
  "dismissed D IH0 S M IH1 S T\n"
  "dismissing D IH0 S M IH1 S IH0 NG\n"
  "disney D IH1 Z N IY0\n"
  "disneyland D IH1 Z N IY0 L AE2 N D\n"
  "disobedience D IH2 S AH0 B IY1 D IY0 AH0 N S\n"
  "disorder D IH0 S AO1 R D ER0\n"
  "disorders D IH0 S AO1 R D ER0 Z\n"
  "disparate D IH1 S P ER0 IH0 T\n"
  "disparity D IH0 S P EH1 R AH0 T IY0\n"
  "displacement D IH0 S P L EY1 S M AH0 N T\n"
  "displayed D IH0 S P L EY1 D\n"
  "displays D IH0 S P L EY1 Z\n"
  "disposable D IH0 S P OW1 Z AH0 B AH0 L\n"
  "disposal D IH0 S P OW1 Z AH0 L\n"
  "disposition D IH2 S P AH0 Z IH1 SH AH0 N\n"
  "disproportionate D IH2 S P R AH0 P AO1 R SH AH0 N IH0 T\n"
  "disproportionately D IH2 S P R AH0 P AO1 R SH AH0 N AH0 T L IY0\n"
  "disqualified D IH0 S K W AA1 L AH0 F AY2 D\n"
  "disregard D IH2 S R IH0 G AA1 R D\n"
  "disrespect D IH2 S R IH0 S P EH1 K T\n"
  "disrespectful D IH2 S R IH0 S P EH1 K T F AH0 L\n"
  "disruption D IH0 S R AH1 P SH AH0 N\n"
  "dissatisfied D IH0 S AE1 T AH0 S F AY2 D\n"
  "dissemination D IH0 S EH2 M AH0 N EY1 SH AH0 N\n"
  "dissertation D IH2 S ER0 T EY1 SH AH0 N\n"
  "dissolution D IH2 S AH0 L UW1 SH AH0 N\n"
  "dissolve D IH0 Z AA1 L V\n"
  "dissolved D IH0 Z AA1 L V D\n"
  "distal D IH1 S T AH0 L\n"
  "distance D IH1 S T AH0 N S\n"
  "distances D IH1 S T AH0 N S AH0 Z\n"
  "distant D IH1 S T AH0 N T\n"
  "distinct D IH0 S T IH1 NG K T\n"
  "distinction D IH0 S T IH1 NG K SH AH0 N\n"
  "distinctions D IH0 S T IH1 NG K SH AH0 N Z\n"
  "distinctive D IH0 S T IH1 NG K T IH0 V\n"
  "distinctly D IH0 S T IH1 NG K T L IY0\n"
  "distributed D IH0 S T R IH1 B Y AH0 T AH0 D\n"
  "distribution D IH2 S T R AH0 B Y UW1 SH AH0 N\n"
  "distributions D IH2 S T R AH0 B Y UW1 SH AH0 N Z\n"
  "distributor D IH0 S T R IH1 B Y AH0 T ER0\n"
  "distributors D IH0 S T R IH1 B Y AH0 T ER0 Z\n"
  "disturbance D IH0 S T ER1 B AH0 N S\n"
  "disturbances D IH0 S T ER1 B AH0 N S AH0 Z\n"
  "diva D IY1 V AH0\n"
  "divergent D AY0 V ER1 JH AH0 N T\n"
  "diverse D AY0 V ER1 S\n"
  "diversified D AY0 V ER1 S AH0 F AY2 D\n"
  "diversion D AY0 V ER1 ZH AH0 N\n"
  "divert D AY0 V ER1 T\n"
  "diverted D AY0 V ER1 T IH0 D\n"
  "dividends D IH1 V AH0 D EH2 N D Z\n"
  "divine D IH0 V AY1 N\n"
  "divinity D IH0 V IH1 N AH0 T IY0\n"
  "divisive D IH0 V AY1 S IH0 V\n"
  "dj D IY1 JH EY1\n"
  "dk D IY1 K EY1\n"
  "dna D IY1 EH2 N EY1\n"
  "dnc D IY1 EH2 N S IY2\n"
  "doctoral D AA1 K T ER0 AH0 L\n"
  "doctorate D AA1 K T ER0 AH0 T\n"
  "doctrine D AA1 K T R AH0 N\n"
  "doctrines D AA1 K T R AH0 N Z\n"
  "documentaries D AA2 K Y AH0 M EH1 N T ER0 IY0 Z\n"
  "documentary D AA2 K Y AH0 M EH1 N T ER0 IY0\n"
  "documented D AA1 K Y AH0 M EH2 N T AH0 D\n"
  "documenting D AA1 K Y AH0 M AH0 N T IH0 NG\n"
  "documents D AA1 K Y AH0 M AH0 N T S\n"
  "dog D AO1 G\n"
  "doggy D AO1 G IY0\n"
  "dogma D AA1 G M AH0\n"
  "dolan D OW1 L AH0 N\n"
  "dollars D AA1 L ER0 Z\n"
  "dolores D AH0 L AO1 R IH0 S\n"
  "dolphin D AA1 L F AH0 N\n"
  "dolphins D AA1 L F AH0 N Z\n"
  "domain D OW0 M EY1 N\n"
  "domains D OW0 M EY1 N Z\n"
  "domestic D AH0 M EH1 S T IH0 K\n"
  "domestically D AH0 M EH1 S T IH0 K L IY0\n"
  "dominance D AA1 M AH0 N AH0 N S\n"
  "dominant D AA1 M AH0 N AH0 N T\n"
  "dominate D AA1 M AH0 N EY2 T\n"
  "dominated D AA1 M AH0 N EY2 T AH0 D\n"
  "dominates D AA1 M AH0 N EY2 T S\n"
  "dominating D AA1 M AH0 N EY2 T IH0 NG\n"
  "domination D AA2 M AH0 N EY1 SH AH0 N\n"
  "dominic D AA1 M AH0 N IH0 K\n"
  "dominican D AH0 M IH1 N AH0 K AH0 N\n"
  "dominion D AH0 M IH1 N Y AH0 N\n"
  "don D AA1 N\n"
  "donald D AA1 N AH0 L D\n"
  "donaldson D AA1 N AH0 L D S AH0 N\n"
  "donate D OW1 N EY2 T\n"
  "donated D OW1 N EY2 T IH0 D\n"
  "donating D OW1 N EY2 T IH0 NG\n"
  "donation D OW0 N EY1 SH AH0 N\n"
  "donations D OW0 N EY1 SH AH0 N Z\n"
  "done D AH1 N\n"
  "donkey D AA1 NG K IY0\n"
  "donna D AA1 N AH0\n"
  "donnie D AA1 N IY0\n"
  "donny D AA1 N IY0\n"
  "donor D OW1 N ER0\n"
  "donors D OW1 N ER0 Z\n"
  "donovan D AA1 N AH0 V AH0 N\n"
  "donut D OW1 N AH2 T\n"
  "donuts D OW1 N AH2 T S\n"
  "doodle D UW1 D AH0 L\n"
  "dopamine D AA1 P AH0 M AY2 N\n"
  "dora D AO1 R AH0\n"
  "dormant D AO1 R M AH0 N T\n"
  "dorothy D AO1 R AH0 TH IY0\n"
  "dorset D AO1 R S IH0 T\n"
  "dos D AO1 S\n"
  "dosage D OW1 S AH0 JH\n"
  "dose D OW1 S\n"
  "doses D OW1 S AH0 Z\n"
  "dossier D AO2 S Y EY1\n"
  "dotted D AA1 T AH0 D\n"
  "doubleyou D AH1 B AH0 L Y UW0\n"
  "doubt D AW1 T\n"
  "doubted D AW1 T IH0 D\n"
  "doubtful D AW1 T F AH0 L\n"
  "doubting D AW1 T IH0 NG\n"
  "doubts D AW1 T S\n"
  "douche D UW1 SH\n"
  "doug D AH1 G\n"
  "dough D OW1\n"
  "douglas D AH1 G L AH0 S\n"
  "dover D OW1 V ER0\n"
  "downtown D AW1 N T AW1 N\n"
  "downward D AW1 N W ER0 D\n"
  "doyle D OY1 L\n"
  "dozen D AH1 Z AH0 N\n"
  "dozens D AH1 Z AH0 N Z\n"
  "dr D R AY1 V\n"
  "dracula D R AE1 K Y UW0 L AH0\n"
  "drama D R AA1 M AH0\n"
  "dramas D R AA1 M AH0 Z\n"
  "dramatic D R AH0 M AE1 T IH0 K\n"
  "dramatically D R AH0 M AE1 T IH0 K L IY0\n"
  "drastically D R AE1 S T IH0 K L IY0\n"
  "drawer D R AO1 R\n"
  "drawers D R AO1 R Z\n"
  "dreaded D R EH1 D IH0 D\n"
  "dreadful D R EH1 D F AH0 L\n"
  "dreamt D R EH1 M T\n"
  "dresden D R EH1 Z D IH0 N\n"
  "driven D R IH1 V AH0 N\n"
  "driveway D R AY1 V W EY2\n"
  "drought D R AW1 T\n"
  "drove D R OW1 V\n"
  "drown D R AW1 N\n"
  "drowned D R AW1 N D\n"
  "drowning D R AW1 N IH0 NG\n"
  "drunken D R AH1 NG K AH0 N\n"
  "dual D UW1 AH0 L\n"
  "dubai D UW0 B AY1\n"
  "dubious D UW1 B IY0 AH0 S\n"
  "duchess D AH1 CH AH0 S\n"
  "dudes D Y UW1 D Z\n"
  "duel D UW1 AH0 L\n"
  "dui D IY1 Y UW1 AY1\n"
  "duly D UW1 L IY0\n"
  "dumb D AH1 M\n"
  "dumbest D AH1 M AH0 S T\n"
  "duncan D AH1 NG K AH0 N\n"
  "dundee D AH0 N D IY1\n"
  "dungeon D AH1 N JH AH0 N\n"
  "dungeons D AH1 N JH AH0 N Z\n"
  "dunham D AH1 N AH0 M\n"
  "dunno D AH0 N OW1\n"
  "duplex D UW1 P L EH2 K S\n"
  "duplicate D UW1 P L AH0 K AH0 T\n"
  "dupont D UW1 P AA0 N T\n"
  "durability D ER0 AH0 B IH1 L IH0 T IY0\n"
  "durant D UH1 R AH0 N T\n"
  "durham D ER1 AH0 M\n"
  "duties D UW1 T IY0 Z\n"
  "duty D UW1 T IY0\n"
  "dvd D IY2 V IY2 D IY1\n"
  "dvds D IY2 V IY2 D IY1 Z\n"
  "dye D AY1\n"
  "dyed D AY1 D\n"
  "dyes D AY1 Z\n"
  "dyke D AY1 K\n"
  "dylan D IH1 L AH0 N\n"
  "dynamite D AY1 N AH0 M AY2 T\n"
  "dynasty D AY1 N AH0 S T IY0\n"
  "dysfunction D IH0 S F AH1 NG K SH AH0 N\n"
  "dysfunctional D IH0 S F AH1 NG K SH AH0 N AH0 L\n"
  "eager IY1 G ER0\n"
  "eagerly IY1 G ER0 L IY0\n"
  "earliest ER1 L IY0 AH0 S T\n"
  "earnest ER1 N IH0 S T\n"
  "earrings IH1 R IH0 NG Z\n"
  "ears IH1 R Z\n"
  "easiest IY1 Z IY0 AH0 S T\n"
  "easily IY1 Z AH0 L IY0\n"
  "easy IY1 Z IY0\n"
  "eaten IY1 T AH0 N\n"
  "ebay IY1 B EY2\n"
  "ebola IY0 B OW1 L AH0\n"
  "ecclesiastical IH0 K L IY2 Z IY0 AE1 S T IH0 K AH0 L\n"
  "echo EH1 K OW0\n"
  "echoed EH1 K OW0 D\n"
  "echoes EH1 K OW0 Z\n"
  "echoing EH1 K OW0 IH0 NG\n"
  "eclectic IH0 K L EH1 K T IH0 K\n"
  "eclipse IH0 K L IH1 P S\n"
  "ecological IY0 K AH0 L AA1 JH IH0 K AH0 L\n"
  "ecology IH0 K AA1 L AH0 JH IY0\n"
  "economic EH2 K AH0 N AA1 M IH0 K\n"
  "economical EH2 K AH0 N AA1 M IH0 K AH0 L\n"
  "economically EH2 K AH0 N AA1 M IH0 K L IY0\n"
  "economics EH2 K AH0 N AA1 M IH0 K S\n"
  "economies IH0 K AA1 N AH0 M IY0 Z\n"
  "economist IH0 K AA1 N AH0 M IH0 S T\n"
  "economists IH0 K AA1 N AH0 M IH0 S T S\n"
  "economy IH0 K AA1 N AH0 M IY0\n"
  "ecosystem IY1 K OW0 S IH2 S T AH0 M\n"
  "ecosystems IY1 K OW0 S IH2 S T AH0 M Z\n"
  "ecstasy EH1 K S T AH0 S IY0\n"
  "ecuador EH1 K W AH0 D AO2 R\n"
  "eden IY1 D AH0 N\n"
  "edible EH1 D AH0 B AH0 L\n"
  "edinburgh EH1 D AH0 N B ER0 OW0\n"
  "edison EH1 D IH0 S AH0 N\n"
  "edit EH1 D AH0 T\n"
  "edith IY1 D IH0 TH\n"
  "edition AH0 D IH1 SH AH0 N\n"
  "editions IH0 D IH1 SH AH0 N Z\n"
  "editorial EH2 D AH0 T AO1 R IY0 AH0 L\n"
  "edmonton EH1 D M AH0 N T AH0 N\n"
  "edna EH1 D N AH0\n"
  "eduardo EH0 D W AA1 R D OW0\n"
  "educate EH1 JH AH0 K EY2 T\n"
  "educated EH1 JH AH0 K EY2 T IH0 D\n"
  "educating EH1 JH AH0 K EY2 T IH0 NG\n"
  "education EH2 JH AH0 K EY1 SH AH0 N\n"
  "educational EH2 JH AH0 K EY1 SH AH0 N AH0 L\n"
  "educator EH1 JH AH0 K EY2 T ER0\n"
  "educators EH1 JH AH0 K EY2 T ER0 Z\n"
  "edward EH1 D W ER0 D\n"
  "edwards EH1 D W ER0 D Z\n"
  "ee IY1\n"
  "eerie IH1 R IY0\n"
  "ef EH1 F\n"
  "effect IH0 F EH1 K T\n"
  "effected IH0 F EH1 K T IH0 D\n"
  "effective IH0 F EH1 K T IH0 V\n"
  "effectively IH0 F EH1 K T IH0 V L IY0\n"
  "effectiveness IH0 F EH1 K T IH0 V N AH0 S\n"
  "effects IH0 F EH1 K T S\n"
  "efficiency IH0 F IH1 SH AH0 N S IY0\n"
  "efficient IH0 F IH1 SH AH0 N T\n"
  "efficiently IH0 F IH1 SH AH0 N T L IY0\n"
  "effort EH1 F ER0 T\n"
  "efforts EH1 F ER0 T S\n"
  "ego IY1 G OW0\n"
  "egypt IY1 JH AH0 P T\n"
  "egyptian IH0 JH IH1 P SH AH0 N\n"
  "egyptians IH0 JH IH1 P SH AH0 N Z\n"
  "eid AY1 D\n"
  "eight EY1 T\n"
  "eighteen EY0 T IY1 N\n"
  "eighty EY1 T IY0\n"
  "eileen AY0 L IY1 N\n"
  "einstein AY1 N S T AY0 N\n"
  "eisenhower AY1 Z AH0 N HH AW2 ER0\n"
  "ejected IH0 JH EH1 K T IH0 D\n"
  "el EH1 L\n"
  "elaborate IH0 L AE1 B R AH0 T\n"
  "elaine IH0 L EY1 N\n"
  "elastic IH0 L AE1 S T IH0 K\n"
  "eldest EH1 L D AH0 S T\n"
  "eleanor EH1 L AH0 N AO0 R\n"
  "elect IH0 L EH1 K T\n"
  "elected IH0 L EH1 K T AH0 D\n"
  "electing IH0 L EH1 K T IH0 NG\n"
  "election IH0 L EH1 K SH AH0 N\n"
  "elections IH0 L EH1 K SH AH0 N Z\n"
  "elective IH0 L EH1 K T IH0 V\n"
  "electoral IH0 L EH1 K T ER0 AH0 L\n"
  "electorate IH0 L EH1 K T ER0 AH0 T\n"
  "electors IH0 L EH1 K T ER0 Z\n"
  "electric IH0 L EH1 K T R IH0 K\n"
  "electrical IH0 L EH1 K T R IH0 K AH0 L\n"
  "electrician IH0 L EH0 K T R IH1 SH AH0 N\n"
  "electricity IH0 L EH2 K T R IH1 S AH0 T IY0\n"
  "electro IH0 L EH1 K T R OW0\n"
  "electrode IH2 L EH1 K T R OW0 D\n"
  "electrodes IH2 L EH1 K T R OW0 D Z\n"
  "electromagnetic IH2 L EH2 K T R OW0 M AE0 G N EH1 T IH0 K\n"
  "electron IH2 L EH1 K T R AA0 N\n"
  "electronic IH2 L EH2 K T R AA1 N IH0 K\n"
  "electronically IH2 L EH2 K T R AA1 N IH0 K AH0 L IY2\n"
  "electronics IH2 L EH2 K T R AA1 N IH0 K S\n"
  "electrons IH2 L EH1 K T R AA0 N Z\n"
  "elegance EH1 L AH0 G AH0 N S\n"
  "elegant EH1 L AH0 G AH0 N T\n"
  "element EH1 L AH0 M AH0 N T\n"
  "elemental EH2 L AH0 M EH1 N T AH0 L\n"
  "elementary EH2 L AH0 M EH1 N T R IY0\n"
  "elements EH1 L AH0 M AH0 N T S\n"
  "elena EH1 L AH0 N AA0\n"
  "elephant EH1 L AH0 F AH0 N T\n"
  "elephants EH1 L AH0 F AH0 N T S\n"
  "elevate EH1 L AH0 V EY2 T\n"
  "elevated EH1 L AH0 V EY2 T IH0 D\n"
  "elevation EH2 L AH0 V EY1 SH AH0 N\n"
  "elevations EH2 L AH0 V EY1 SH AH0 N Z\n"
  "elevator EH1 L AH0 V EY2 T ER0\n"
  "elevators EH1 L AH0 V EY2 T ER0 Z\n"
  "eleven IH0 L EH1 V AH0 N\n"
  "eleventh IH0 L EH1 V AH0 N TH\n"
  "eli IY1 L AY0\n"
  "elias AH0 L AY1 AH0 S\n"
  "eligibility EH2 L IH0 JH AH0 B IH1 L IH0 T IY0\n"
  "eligible EH1 L AH0 JH AH0 B AH0 L\n"
  "elijah EH0 L AY1 JH AH0\n"
  "eliminate IH0 L IH1 M AH0 N EY2 T\n"
  "eliminated IH0 L IH1 M AH0 N EY2 T IH0 D\n"
  "eliminates IH0 L IH1 M AH0 N EY2 T S\n"
  "eliminating IH0 L IH1 M AH0 N EY2 T IH0 NG\n"
  "elimination IH0 L IH2 M AH0 N EY1 SH AH0 N\n"
  "eliot EH1 L IY0 AH0 T\n"
  "elise AH0 L IY1 S\n"
  "elite IH0 L IY1 T\n"
  "elites IH0 L IY1 T S\n"
  "eliza IH0 L AY1 Z AH0\n"
  "elizabeth IH0 L IH1 Z AH0 B AH0 TH\n"
  "ella EH1 L AH0\n"
  "ellen EH1 L AH0 N\n"
  "elliot EH1 L IY0 AH0 T\n"
  "elliott EH1 L IY0 AH0 T\n"
  "ellison EH1 L IH0 S AH0 N\n"
  "elongated IH0 L AO1 NG G EY0 T AH0 D\n"
  "elsa EH1 L S AH0\n"
  "elusive IH0 L UW1 S IH0 V\n"
  "em EH1 M\n"
  "email IY0 M EY1 L\n"
  "emailed IY0 M EY1 L D\n"
  "emails IY0 M EY1 L Z\n"
  "emancipation IH0 M AE2 N S AH0 P EY1 SH AH0 N\n"
  "embarrass IH0 M B EH1 R AH0 S\n"
  "embarrassed IH0 M B EH1 R AH0 S T\n"
  "embarrassing IH0 M B EH1 R AH0 S IH0 NG\n"
  "embarrassment IH0 M B EH1 R AH0 S M AH0 N T\n"
  "embassy EH1 M B AH0 S IY0\n"
  "embedded EH0 M B EH1 D IH0 D\n"
  "emblem EH1 M B L AH0 M\n"
  "embodied IH0 M B AA1 D IY0 D\n"
  "embodiment EH0 M B AA1 D IY0 M AH0 N T\n"
  "embroidered EH0 M B R OY1 D ER0 D\n"
  "embryo EH1 M B R IY0 OW2\n"
  "embryos EH1 M B R IY0 OW2 Z\n"
  "emerald EH1 M R AH0 L D\n"
  "emerge IH0 M ER1 JH\n"
  "emerged IH0 M ER1 JH D\n"
  "emergence IH0 M ER1 JH AH0 N S\n"
  "emergencies IH0 M ER1 JH AH0 N S IY0 Z\n"
  "emergency IH0 M ER1 JH AH0 N S IY0\n"
  "emerges IH0 M ER1 JH IH0 Z\n"
  "emerging IH0 M ER1 JH IH0 NG\n"
  "emeritus IH0 M EH1 R AH0 T AH0 S\n"
  "emigration EH2 M AH0 G R EY1 SH AH0 N\n"
  "eminem EH1 M AH0 N AH0 M\n"
  "eminent EH1 M AH0 N AH0 N T\n"
  "emirates EH1 M ER0 AH0 T S\n"
  "emission IH0 M IH1 SH AH0 N\n"
  "emissions IH0 M IH1 SH AH0 N Z\n"
  "emit IH0 M IH1 T\n"
  "emitted IH0 M IH1 T AH0 D\n"
  "emma EH1 M AH0\n"
  "emmanuel IH0 M AE1 N Y UW0 AH0 L\n"
  "emory EH1 M ER0 IY0\n"
  "emotion IH0 M OW1 SH AH0 N\n"
  "emotional IH0 M OW1 SH AH0 N AH0 L\n"
  "emotionally IH0 M OW1 SH N AH0 L IY0\n"
  "emotions IH0 M OW1 SH AH0 N Z\n"
  "empathy EH1 M P AH0 TH IY0\n"
  "emphasis EH1 M F AH0 S AH0 S\n"
  "emphasize EH1 M F AH0 S AY2 Z\n"
  "emphasized EH1 M F AH0 S AY2 Z D\n"
  "emphasizes EH1 M F AH0 S AY2 Z AH0 Z\n"
  "emphasizing EH1 M F AH0 S AY2 Z IH0 NG\n"
  "empire EH1 M P AY0 ER0\n"
  "empires EH1 M P AY0 ER0 Z\n"
  "employed EH0 M P L OY1 D\n"
  "employees EH0 M P L OY1 IY0 Z\n"
  "employer EH0 M P L OY1 ER0\n"
  "employing EH0 M P L OY1 IH0 NG\n"
  "employment EH0 M P L OY1 M AH0 N T\n"
  "employs EH0 M P L OY1 Z\n"
  "empower IH0 M P AW1 ER0\n"
  "empowered IH0 M P AW1 ER0 D\n"
  "empowering IH0 M P AW1 ER0 IH0 NG\n"
  "empowerment IH0 M P AW1 ER0 M AH0 N T\n"
  "emptied EH1 M P T IY0 D\n"
  "emptiness EH1 M P T IY0 N AH0 S\n"
  "ems IY1 EH1 M EH1 S\n"
  "emulate EH1 M Y AH0 L EY2 T\n"
  "en EH1 N\n"
  "enable EH0 N EY1 B AH0 L\n"
  "enabled EH0 N EY1 B AH0 L D\n"
  "enables EH0 N EY1 B AH0 L Z\n"
  "enabling EH0 N EY1 B AH0 L IH0 NG\n"
  "enact IH0 N AE1 K T\n"
  "enacted EH0 N AE1 K T AH0 D\n"
  "enamel IH0 N AE1 M AH0 L\n"
  "enclosure EH0 N K L OW1 ZH ER0\n"
  "encompass EH0 N K AH1 M P AH0 S\n"
  "encompasses EH0 N K AH1 M P AH0 S AH0 Z\n"
  "encompassing EH0 N K AH1 M P AH0 S IH0 NG\n"
  "encore AA1 N K AO2 R\n"
  "encounter IH0 N K AW1 N T ER0\n"
  "encountered IH0 N K AW1 N T ER0 D\n"
  "encounters IH0 N K AW1 N T ER0 Z\n"
  "encourage EH0 N K ER1 IH0 JH\n"
  "encouraged EH0 N K ER1 IH0 JH D\n"
  "encouragement EH0 N K ER1 IH0 JH M AH0 N T\n"
  "encourages EH0 N K ER1 IH0 JH IH0 Z\n"
  "encouraging EH0 N K ER1 IH0 JH IH0 NG\n"
  "encyclopedia IH0 N S AY2 K L AH0 P IY1 D IY0 AH0\n"
  "endangered EH0 N D EY1 N JH ER0 D\n"
  "endeavor IH0 N D EH1 V ER0\n"
  "endeavors IH0 N D EH1 V ER0 Z\n"
  "endeavour IH0 N D EH1 V ER0\n"
  "endless EH1 N D L AH0 S\n"
  "endlessly EH1 N D L AH0 S L IY0\n"
  "endorsement EH0 N D AO1 R S M AH0 N T\n"
  "endorsements EH0 N D AO1 R S M AH0 N T S\n"
  "endowed EH0 N D AW1 D\n"
  "endowment EH0 N D AW1 M AH0 N T\n"
  "endurance EH1 N D ER0 AH0 N S\n"
  "endure EH0 N D Y UH1 R\n"
  "endured EH0 N D Y UH1 R D\n"
  "enduring EH0 N D Y UH1 R IH0 NG\n"
  "enemies EH1 N AH0 M IY0 Z\n"
  "enemy EH1 N AH0 M IY0\n"
  "energetic EH2 N ER0 JH EH1 T IH0 K\n"
  "energies EH1 N ER0 JH IY0 Z\n"
  "enforcement EH0 N F AO1 R S M AH0 N T\n"
  "engage EH0 N G EY1 JH\n"
  "engaged EH0 N G EY1 JH D\n"
  "engagement EH0 N G EY1 JH M AH0 N T\n"
  "engagements EH0 N G EY1 JH M AH0 N T S\n"
  "engages EH0 N G EY1 JH IH0 Z\n"
  "engaging EH0 N G EY1 JH IH0 NG\n"
  "engine EH1 N JH AH0 N\n"
  "engineer EH1 N JH AH0 N IH1 R\n"
  "engineered EH2 N JH AH0 N IY1 R D\n"
  "engineering EH1 N JH AH0 N IH1 R IH0 NG\n"
  "engineers EH1 N JH AH0 N IH1 R Z\n"
  "engines EH1 N JH AH0 N Z\n"
  "england IH1 NG G L AH0 N D\n"
  "english IH1 NG G L IH0 SH\n"
  "englishman IH1 NG G L IH0 SH M AH0 N\n"
  "engraved IH0 N G R EY1 V D\n"
  "engraving IH0 N G R EY1 V IH0 NG\n"
  "enhancement EH0 N HH AE1 N S M AH0 N T\n"
  "enjoyed EH2 N JH OY1 D\n"
  "enjoying EH2 N JH OY1 IH0 NG\n"
  "enjoyment EH2 N JH OY1 M AH0 N T\n"
  "enjoys EH2 N JH OY1 Z\n"
  "enlightened EH2 N L AY1 T AH0 N D\n"
  "enlightenment EH2 N L AY1 T AH0 N M AH0 N T\n"
  "enormous IH0 N AO1 R M AH0 S\n"
  "enormously IH0 N AO1 R M AH0 S L IY0\n"
  "enough IH0 N AH1 F\n"
  "enquiry IH0 N K W AY1 R IY2\n"
  "enraged EH0 N R EY1 JH D\n"
  "enrichment EH0 N R IH1 CH M AH0 N T\n"
  "enrique EH0 N R IY1 K EY0\n"
  "enroll EH0 N R OW1 L\n"
  "enrolled EH0 N R OW1 L D\n"
  "enrollment EH0 N R OW1 L M AH0 N T\n"
  "ensemble AA0 N S AA1 M B AH0 L\n"
  "ensign EH1 N S AH0 N\n"
  "ensued IH0 N S UW1 D\n"
  "ensure EH0 N SH UH1 R\n"
  "ensured EH0 N SH UH1 R D\n"
  "ensures EH0 N SH UH1 R Z\n"
  "ensuring EH0 N SH UH1 R IH0 NG\n"
  "entails IH0 N T EY1 L Z\n"
  "entered EH1 N T ER0 D\n"
  "entering EH1 N T ER0 IH0 NG\n"
  "entertainment EH2 N T ER0 T EY1 N M AH0 N T\n"
  "enthusiasm IH0 N TH UW1 Z IY0 AE2 Z AH0 M\n"
  "enthusiast EH0 N TH UW1 Z IY0 AE2 S T\n"
  "enthusiastic IH0 N TH UW2 Z IY0 AE1 S T IH0 K\n"
  "enthusiastically IH0 N TH UW2 Z IY0 AE1 S T IH0 K L IY0\n"
  "enthusiasts EH0 N TH UW1 Z IY0 AE2 S T S\n"
  "entire IH0 N T AY1 ER0\n"
  "entirely IH0 N T AY1 ER0 L IY0\n"
  "entirety IH0 N T AY1 ER0 T IY0\n"
  "entities EH1 N T IH0 T IY0 Z\n"
  "entitled EH0 N T AY1 T AH0 L D\n"
  "entitlement EH0 N T AY1 T AH0 L M AH0 N T\n"
  "entrance EH1 N T R AH0 N S\n"
  "entrances EH1 N T R AH0 N S AH0 Z\n"
  "entrants EH1 N T R AH0 N T S\n"
  "entrepreneur AA2 N T R AH0 P R AH0 N ER1\n"
  "entrepreneurial AA2 N T R AH0 P R AH0 N ER1 IY0 AH0 L\n"
  "entrepreneurs AA2 N T R AH0 P R AH0 N ER1 Z\n"
  "entrepreneurship AA2 N T R AH0 P R AH0 N ER1 SH IH0 P\n"
  "entries EH1 N T R IY0 Z\n"
  "entropy EH1 N T R AH0 P IY0\n"
  "entrusted EH0 N T R AH1 S T IH0 D\n"
  "envelope EH1 N V AH0 L OW2 P\n"
  "envelopes EH1 N V AH0 L OW2 P S\n"
  "environment IH0 N V AY1 R AH0 N M AH0 N T\n"
  "environmental IH0 N V AY2 R AH0 N M EH1 N T AH0 L\n"
  "environmentally IH0 N V AY2 R AH0 N M EH1 N T AH0 L IY0\n"
  "environments IH0 N V AY1 R AH0 N M AH0 N T S\n"
  "enzyme EH1 N Z AY2 M\n"
  "enzymes EH1 N Z AY2 M Z\n"
  "epa IY2 P IY2 EY1\n"
  "epidemiology EH2 P AH0 D EH2 M IY0 AA1 L AH0 JH IY0\n"
  "epilepsy EH1 P AH0 L EH2 P S IY0\n"
  "episcopal IH0 P IH1 S K AH0 P AH0 L\n"
  "episode EH1 P AH0 S OW2 D\n"
  "episodes EH1 P AH0 S OW2 D Z\n"
  "epitome IH0 P IH1 T AH0 M IY0\n"
  "equal IY1 K W AH0 L\n"
  "equality IH0 K W AA1 L AH0 T IY0\n"
  "equally IY1 K W AH0 L IY0\n"
  "equals IY1 K W AH0 L Z\n"
  "equation IH0 K W EY1 ZH AH0 N\n"
  "equations IH0 K W EY1 ZH AH0 N Z\n"
  "equator IH0 K W EY1 T ER0\n"
  "equilibrium IY2 K W AH0 L IH1 B R IY0 AH0 M\n"
  "equip IH0 K W IH1 P\n"
  "equipment IH0 K W IH1 P M AH0 N T\n"
  "equipped IH0 K W IH1 P T\n"
  "equity EH1 K W AH0 T IY0\n"
  "equivalent IH0 K W IH1 V AH0 L AH0 N T\n"
  "er ER0\n"
  "era EH1 R AH0\n"
  "eradicate IH0 R AE1 D AH0 K EY2 T\n"
  "erase IH0 R EY1 S\n"
  "erased IH0 R EY1 S T\n"
  "erect IH0 R EH1 K T\n"
  "erected IH0 R EH1 K T AH0 D\n"
  "erection IH0 R EH1 K SH AH0 N\n"
  "erica EH1 R IH0 K AH0\n"
  "erie IH1 R IY0\n"
  "ernest ER1 N AH0 S T\n"
  "eroded IH0 R OW1 D AH0 D\n"
  "erosion IH0 R OW1 ZH AH0 N\n"
  "erotic IH0 R AA1 T IH0 K\n"
  "errands EH1 R AH0 N D Z\n"
  "erratic IH0 R AE1 T IH0 K\n"
  "error EH1 R ER0\n"
  "errors EH1 R ER0 Z\n"
  "erupted IY2 R AH1 P T IH0 D\n"
  "eruption IY2 R AH1 P SH AH0 N\n"
  "es EH1 S\n"
  "escalate EH1 S K AH0 L EY2 T\n"
  "escalated EH1 S K AH0 L EY2 T IH0 D\n"
  "escalating EH1 S K AH0 L EY2 T IH0 NG\n"
  "escalation EH2 S K AH0 L EY1 SH AH0 N\n"
  "escape IH0 S K EY1 P\n"
  "escaped IH0 S K EY1 P T\n"
  "escapes IH0 S K EY1 P S\n"
  "escaping IH0 S K EY1 P IH0 NG\n"
  "especially AH0 S P EH1 SH L IY0\n"
  "espionage EH1 S P IY0 AH0 N AA0 JH\n"
  "espn IY1 EH1 S P IY1 EH1 N\n"
  "esque EH1 S K\n"
  "essays EH0 S EY1 Z\n"
  "essence EH1 S AH0 N S\n"
  "essex EH1 S IH0 K S\n"
  "establish IH0 S T AE1 B L IH0 SH\n"
  "established IH0 S T AE1 B L IH0 SH T\n"
  "establishes IH0 S T AE1 B L IH0 SH IH0 Z\n"
  "establishing IH0 S T AE1 B L IH0 SH IH0 NG\n"
  "establishment IH0 S T AE1 B L IH0 SH M AH0 N T\n"
  "establishments EH0 S T AE1 B L IH0 SH M AH0 N T S\n"
  "estate IH0 S T EY1 T\n"
  "estates IH0 S T EY1 T S\n"
  "esteem AH0 S T IY1 M\n"
  "esteemed IH0 S T IY1 M D\n"
  "esther EH1 S T ER0\n"
  "estimate EH1 S T AH0 M AH0 T\n"
  "estimated EH1 S T AH0 M EY2 T AH0 D\n"
  "estimates EH1 S T AH0 M AH0 T S\n"
  "estimating EH1 S T AH0 M EY2 T IH0 NG\n"
  "estimation EH2 S T AH0 M EY1 SH AH0 N\n"
  "estonia EH0 S T OW1 N IY0 AH0\n"
  "estrogen EH1 S T R AH0 JH AH0 N\n"
  "estuary EH1 S CH UW0 EH2 R IY0\n"
  "etc EH2 T S EH1 T ER0 AH0\n"
  "eternal IH0 T ER1 N AH0 L\n"
  "eternally IH0 T ER1 N AH0 L IY0\n"
  "eternity IH0 T ER1 N AH0 T IY0\n"
  "ethan IY1 TH AH0 N\n"
  "ethanol EH1 TH AH0 N AO2 L\n"
  "ethel EH1 TH AH0 L\n"
  "ether IY1 TH ER0\n"
  "ethernet IY1 TH ER0 N EH2 T\n"
  "ethiopia IY2 TH IY0 OW1 P IY0 AH0\n"
  "ethiopian IY2 TH IY0 OW1 P IY0 AH0 N\n"
  "ethos IY1 TH AA0 S\n"
  "etiquette EH1 T AH0 K AH0 T\n"
  "eu IY1 Y UW2\n"
  "eureka Y UH0 R IY1 K AH0\n"
  "europa Y UH0 R OW1 P AH0\n"
  "europe Y UH1 R AH0 P\n"
  "european Y UH2 R AH0 P IY1 AH0 N\n"
  "europeans Y UH2 R AH0 P IY1 AH0 N Z\n"
  "euros Y UW1 R OW2 Z\n"
  "eva EY1 V AH0\n"
  "evacuate IH0 V AE1 K Y AH0 EY2 T\n"
  "evacuated IH0 V AE1 K Y AH0 W EY2 T IH0 D\n"
  "evacuation IH0 V AE2 K Y AH0 W EY1 SH AH0 N\n"
  "evade IH0 V EY1 D\n"
  "evaluate IH0 V AE1 L Y UW0 EY2 T\n"
  "evaluated IH0 V AE1 L Y UW0 EY2 T AH0 D\n"
  "evaluating IH0 V AE1 L Y UW0 EY2 T IH0 NG\n"
  "evaluation IH0 V AE2 L Y UW0 EY1 SH AH0 N\n"
  "evaluations IH0 V AE2 L Y UW0 EY1 SH AH0 N Z\n"
  "evan EH1 V AH0 N\n"
  "evangelical IY2 V AE0 N JH EH1 L IH0 K AH0 L\n"
  "evans EH1 V AH0 N Z\n"
  "evasion IH0 V EY1 ZH AH0 N\n"
  "evelyn EH1 V AH0 L AH0 N\n"
  "even IY1 V IH0 N\n"
  "evening IY1 V N IH0 NG\n"
  "evenings IY1 V N IH0 NG Z\n"
  "evenly IY1 V AH0 N L IY0\n"
  "eventually IH0 V EH1 N CH AH0 W AH0 L IY0\n"
  "everest EH1 V ER0 AH0 S T\n"
  "everett EH1 V ER0 AH0 T\n"
  "everybody EH1 V R IY0 B AA2 D IY0\n"
  "everyday EH1 V R IY0 D EY1\n"
  "everyone EH1 V R IY0 W AH2 N\n"
  "everything EH1 V R IY0 TH IH2 NG\n"
  "everytime EH1 V R IY0 T AY2 M\n"
  "everywhere EH1 V R IY0 W EH2 R\n"
  "evicted IH0 V IH1 K T IH0 D\n"
  "eviction IH0 V IH1 K SH AH0 N\n"
  "evidence EH1 V AH0 D AH0 N S\n"
  "evidenced EH1 V IH0 D AH0 N S T\n"
  "evident EH1 V AH0 D AH0 N T\n"
  "evidently EH1 V AH0 D AH0 N T L IY0\n"
  "evil IY1 V AH0 L\n"
  "evils IY1 V AH0 L Z\n"
  "evoke IH0 V OW1 K\n"
  "evolution EH2 V AH0 L UW1 SH AH0 N\n"
  "evolutionary EH2 V AH0 L UW1 SH AH0 N EH2 R IY0\n"
  "evolve IH0 V AA1 L V\n"
  "evolved IH0 V AA1 L V D\n"
  "evolving IH0 V AA1 L V IH0 NG\n"
  "ewing Y UW1 IH0 NG\n"
  "ex EH1 K S\n"
  "exact IH0 G Z AE1 K T\n"
  "exactly IH0 G Z AE1 K T L IY0\n"
  "exaggerated IH0 G Z AE1 JH ER0 EY2 T AH0 D\n"
  "exaggeration IH0 G Z AE2 JH ER0 EY1 SH AH0 N\n"
  "exam IH0 G Z AE1 M\n"
  "examination IH0 G Z AE2 M AH0 N EY1 SH AH0 N\n"
  "examinations IH0 G Z AE2 M AH0 N EY1 SH AH0 N Z\n"
  "examine IH0 G Z AE1 M IH0 N\n"
  "examined IH0 G Z AE1 M AH0 N D\n"
  "examiner IH0 G Z AE1 M AH0 N ER0\n"
  "examines IH0 G Z AE1 M AH0 N Z\n"
  "examining IH0 G Z AE1 M IH0 N IH0 NG\n"
  "example IH0 G Z AE1 M P AH0 L\n"
  "examples IH0 G Z AE1 M P AH0 L Z\n"
  "exams IH0 G Z AE1 M Z\n"
  "excavated EH1 K S K AH0 V EY2 T IH0 D\n"
  "excavation EH2 K S K AH0 V EY1 SH AH0 N\n"
  "excavations EH2 K S K AH0 V EY1 SH AH0 N Z\n"
  "exceed IH0 K S IY1 D\n"
  "exceeded IH0 K S IY1 D AH0 D\n"
  "exceeding IH0 K S IY1 D IH0 NG\n"
  "exceedingly IH0 K S IY1 D IH0 NG L IY0\n"
  "exceeds IH0 K S IY1 D Z\n"
  "excel IH0 K S EH1 L\n"
  "excellence EH1 K S AH0 L AH0 N S\n"
  "excellency EH1 K S L EH1 N S IY0\n"
  "excellent EH1 K S AH0 L AH0 N T\n"
  "except IH0 K S EH1 P T\n"
  "exception IH0 K S EH1 P SH AH0 N\n"
  "exceptional IH0 K S EH1 P SH AH0 N AH0 L\n"
  "exceptionally IH0 K S EH1 P SH AH0 N AH0 L IY0\n"
  "exceptions IH0 K S EH1 P SH AH0 N Z\n"
  "excerpt EH1 K S ER0 P T\n"
  "excerpts EH1 K S ER0 P T S\n"
  "excess EH1 K S EH2 S\n"
  "excessive IH0 K S EH1 S IH0 V\n"
  "excessively IH0 K S EH1 S IH0 V L IY0\n"
  "exchange IH0 K S CH EY1 N JH\n"
  "exchanged IH0 K S CH EY1 N JH D\n"
  "exchanges IH0 K S CH EY1 N JH AH0 Z\n"
  "exchanging IH0 K S CH EY1 N JH IH0 NG\n"
  "excise EH0 K S AY1 S\n"
  "excite IH0 K S AY1 T\n"
  "excited IH0 K S AY1 T AH0 D\n"
  "excitement IH0 K S AY1 T M AH0 N T\n"
  "exciting IH0 K S AY1 T IH0 NG\n"
  "exclude IH0 K S K L UW1 D\n"
  "excluded IH0 K S K L UW1 D AH0 D\n"
  "excludes IH0 K S K L UW1 D Z\n"
  "excluding IH0 K S K L UW1 D IH0 NG\n"
  "exclusion IH0 K S K L UW1 ZH AH0 N\n"
  "exclusive IH0 K S K L UW1 S IH0 V\n"
  "exclusively IH0 K S K L UW1 S IH0 V L IY0\n"
  "excursion IH0 K S K ER1 ZH AH0 N\n"
  "excursions IH0 K S K ER1 ZH AH0 N Z\n"
  "excuse IH0 K S K Y UW1 S\n"
  "excused IH0 K S K Y UW1 Z D\n"
  "excuses IH0 K S K Y UW1 S IH0 Z\n"
  "exec EH2 G Z EH1 K\n"
  "execute EH1 K S AH0 K Y UW2 T\n"
  "executed EH1 K S AH0 K Y UW2 T IH0 D\n"
  "executing EH1 K S AH0 K Y UW2 T IH0 NG\n"
  "execution EH2 K S AH0 K Y UW1 SH AH0 N\n"
  "executions EH2 K S AH0 K Y UW1 SH AH0 N Z\n"
  "executive IH0 G Z EH1 K Y AH0 T IH0 V\n"
  "executives IH0 G Z EH1 K Y AH0 T IH0 V Z\n"
  "exemplary IH0 G Z EH1 M P L ER0 IY0\n"
  "exempt IH0 G Z EH1 M P T\n"
  "exemption IH0 G Z EH1 M P SH AH0 N\n"
  "exemptions IH0 G Z EH1 M P SH AH0 N Z\n"
  "exercise EH1 K S ER0 S AY2 Z\n"
  "exercised EH1 K S ER0 S AY2 Z D\n"
  "exercises EH1 K S ER0 S AY2 Z AH0 Z\n"
  "exercising EH1 K S ER0 S AY2 Z IH0 NG\n"
  "exert IH0 G Z ER1 T\n"
  "exeter EH1 K S IH0 T ER0\n"
  "exhaust IH0 G Z AO1 S T\n"
  "exhausted IH0 G Z AO1 S T IH0 D\n"
  "exhausting IH0 G Z AO1 S T IH0 NG\n"
  "exhaustion IH0 G Z AO1 S CH AH0 N\n"
  "exhaustive IH0 G Z AO1 S T IH0 V\n"
  "exhibit IH0 G Z IH1 B IH0 T\n"
  "exhibited IH0 G Z IH1 B AH0 T AH0 D\n"
  "exhibiting IH0 G Z IH1 B IH0 T IH0 NG\n"
  "exhibition EH2 K S AH0 B IH1 SH AH0 N\n"
  "exhibitions EH2 K S AH0 B IH1 SH AH0 N Z\n"
  "exhibits IH0 G Z IH1 B AH0 T S\n"
  "exile EH1 G Z AY2 L\n"
  "exiled EH1 G Z AY2 L D\n"
  "exist IH0 G Z IH1 S T\n"
  "existed IH0 G Z IH1 S T AH0 D\n"
  "existence EH0 G Z IH1 S T AH0 N S\n"
  "existent EH0 G Z IH1 S T AH0 N T\n"
  "existential EH2 G Z IH2 S T EH1 N SH AH0 L\n"
  "existing IH0 G Z IH1 S T IH0 NG\n"
  "exists IH0 G Z IH1 S T S\n"
  "exit EH1 G Z IH0 T\n"
  "exited EH1 G Z AH0 T IH0 D\n"
  "exiting EH1 G Z IH0 T IH0 NG\n"
  "exits EH1 G Z IH0 T S\n"
  "exodus EH1 K S AH0 D AH0 S\n"
  "exotic IH0 G Z AA1 T IH0 K\n"
  "expand IH0 K S P AE1 N D\n"
  "expanded IH0 K S P AE1 N D AH0 D\n"
  "expanding IH0 K S P AE1 N D IH0 NG\n"
  "expands IH0 K S P AE1 N D Z\n"
  "expansion IH0 K S P AE1 N SH AH0 N\n"
  "expansions IH0 K S P AE1 N SH AH0 N Z\n"
  "expansive IH0 K S P AE1 N S IH0 V\n"
  "expect IH0 K S P EH1 K T\n"
  "expectancy IH0 K S P EH1 K T AH0 N S IY0\n"
  "expected IH0 K S P EH1 K T AH0 D\n"
  "expecting IH0 K S P EH1 K T IH0 NG\n"
  "expects IH0 K S P EH1 K T S\n"
  "expedition EH2 K S P AH0 D IH1 SH AH0 N\n"
  "expeditions EH2 K S P AH0 D IH1 SH AH0 N Z\n"
  "expel IH0 K S P EH1 L\n"
  "expelled IH0 K S P EH1 L D\n"
  "expenditure IH0 K S P EH1 N D AH0 CH ER0\n"
  "expenditures IH0 K S P EH1 N D AH0 CH ER0 Z\n"
  "expense IH0 K S P EH1 N S\n"
  "expenses IH0 K S P EH1 N S AH0 Z\n"
  "expensive IH0 K S P EH1 N S IH0 V\n"
  "experience IH0 K S P IH1 R IY0 AH0 N S\n"
  "experienced IH0 K S P IH1 R IY0 AH0 N S T\n"
  "experiences IH0 K S P IH1 R IY0 AH0 N S IH0 Z\n"
  "experiencing IH0 K S P IH1 R IY0 AH0 N S IH0 NG\n"
  "experiment IH0 K S P EH1 R AH0 M AH0 N T\n"
  "experimental IH0 K S P EH2 R IH0 M EH1 N T AH0 L\n"
  "experimentation IH0 K S P EH2 R AH0 M AH0 N T EY1 SH AH0 N\n"
  "experimented IH0 K S P EH1 R AH0 M AH0 N T AH0 D\n"
  "experimenting EH0 K S P EH1 R AH0 M EH2 N T IH0 NG\n"
  "experiments IH0 K S P EH1 R AH0 M AH0 N T S\n"
  "expert EH1 K S P ER0 T\n"
  "expertise EH2 K S P ER0 T IY1 Z\n"
  "experts EH1 K S P ER0 T S\n"
  "expiration EH2 K S P ER0 EY1 SH AH0 N\n"
  "expire IH0 K S P AY1 R\n"
  "expired IH0 K S P AY1 R D\n"
  "expires IH0 K S P AY1 ER0 Z\n"
  "explain IH0 K S P L EY1 N\n"
  "explained IH0 K S P L EY1 N D\n"
  "explaining IH0 K S P L EY1 N IH0 NG\n"
  "explains IH0 K S P L EY1 N Z\n"
  "explanation EH2 K S P L AH0 N EY1 SH AH0 N\n"
  "explanations EH2 K S P L AH0 N EY1 SH AH0 N Z\n"
  "explanatory IH0 K S P L AE1 N AH0 T AO2 R IY0\n"
  "explicit IH0 K S P L IH1 S AH0 T\n"
  "explicitly IH0 K S P L IH1 S AH0 T L IY0\n"
  "explode IH0 K S P L OW1 D\n"
  "exploded IH0 K S P L OW1 D AH0 D\n"
  "explodes IH0 K S P L OW1 D Z\n"
  "exploding IH0 K S P L OW1 D IH0 NG\n"
  "exploited EH1 K S P L OY2 T AH0 D\n"
  "explore IH0 K S P L AO1 R\n"
  "explored IH0 K S P L AO1 R D\n"
  "explorer IH0 K S P L AO1 R ER0\n"
  "explorers IH0 K S P L AO1 R ER0 Z\n"
  "explores IH0 K S P L AO1 R Z\n"
  "exploring IH0 K S P L AO1 R IH0 NG\n"
  "explosion IH0 K S P L OW1 ZH AH0 N\n"
  "explosions IH0 K S P L OW1 ZH AH0 N Z\n"
  "explosive IH0 K S P L OW1 S IH0 V\n"
  "explosives IH0 K S P L OW1 S IH0 V Z\n"
  "exported IH0 K S P AO1 R T AH0 D\n"
  "exporter IH0 K S P AO1 R T ER0\n"
  "exporters IH0 K S P AO1 R T ER0 Z\n"
  "exporting IH0 K S P AO1 R T IH0 NG\n"
  "expose IH0 K S P OW1 Z\n"
  "exposed IH0 K S P OW1 Z D\n"
  "exposes IH0 K S P OW1 Z IH0 Z\n"
  "exposing IH0 K S P OW1 Z IH0 NG\n"
  "exposition EH2 K S P AH0 Z IH1 SH AH0 N\n"
  "exposure IH0 K S P OW1 ZH ER0\n"
  "exposures IH0 K S P OW1 ZH ER0 Z\n"
  "express IH0 K S P R EH1 S\n"
  "expressed IH0 K S P R EH1 S T\n"
  "expresses IH0 K S P R EH1 S AH0 Z\n"
  "expressing IH0 K S P R EH1 S IH0 NG\n"
  "expression IH0 K S P R EH1 SH AH0 N\n"
  "expressions IH0 K S P R EH1 SH AH0 N Z\n"
  "expressive IH0 K S P R EH1 S IH0 V\n"
  "expulsion IH0 K S P AH1 L SH AH0 N\n"
  "exquisite EH1 K S K W AH0 Z AH0 T\n"
  "extant EH1 K S T AH0 N T\n"
  "extend IH0 K S T EH1 N D\n"
  "extended IH0 K S T EH1 N D AH0 D\n"
  "extending IH0 K S T EH1 N D IH0 NG\n"
  "extends IH0 K S T EH1 N D Z\n"
  "extension IH0 K S T EH1 N SH AH0 N\n"
  "extensions IH0 K S T EH1 N SH AH0 N Z\n"
  "extensive IH0 K S T EH1 N S IH0 V\n"
  "extensively IH0 K S T EH1 N S IH0 V L IY0\n"
  "extent IH0 K S T EH1 N T\n"
  "exterior IH0 K S T IH1 R IY0 ER0\n"
  "external IH0 K S T ER1 N AH0 L\n"
  "externally IH0 K S T ER1 N AH0 L IY0\n"
  "extinct IH0 K S T IH1 NG K T\n"
  "extinction IH0 K S T IH1 NG K SH AH0 N\n"
  "extra EH1 K S T R AH0\n"
  "extradition EH2 K S T R AH0 D IH1 SH AH0 N\n"
  "extraordinarily EH0 K S T R AO2 R D AH0 N EH1 R AH0 L IY0\n"
  "extraordinary EH2 K S T R AH0 AO1 R D AH0 N EH2 R IY0\n"
  "extras EH1 K S T R AH0 Z\n"
  "extravagant EH0 K S T R AE1 V AH0 G AH0 N T\n"
  "extremism EH2 K S T R EH1 M IH0 Z AH0 M\n"
  "extremist EH0 K S T R IY1 M IH0 S T\n"
  "extremists EH0 K S T R IY1 M AH0 S T S\n"
  "eye AY1\n"
  "eyebrow AY1 B R AW2\n"
  "eyebrows AY1 B R AW2 Z\n"
  "eyed AY1 D\n"
  "eyes AY1 Z\n"
  "eyesight AY1 S AY2 T\n"
  "eyewitness AY1 W IH1 T N AH0 S\n"
  "ezekiel EH1 Z IH0 K IY2 L\n"
  "ezra EH1 Z R AH0\n"
  "f EH1 F\n"
  "fabulous F AE1 B Y AH0 L AH0 S\n"
  "facade F AH0 S AA1 D\n"
  "facebook F EY1 S B UH2 K\n"
  "facets F AE1 S AH0 T S\n"
  "facilitate F AH0 S IH1 L AH0 T EY2 T\n"
  "facilitated F AH0 S IH1 L AH0 T EY2 T IH0 D\n"
  "facilitates F AH0 S IH1 L AH0 T EY2 T S\n"
  "facilitating F AH0 S IH1 L AH0 T EY2 T IH0 NG\n"
  "facilities F AH0 S IH1 L AH0 T IY0 Z\n"
  "facility F AH0 S IH1 L IH0 T IY0\n"
  "facto F AE1 K T OW0\n"
  "factories F AE1 K T ER0 IY0 Z\n"
  "factory F AE1 K T ER0 IY0\n"
  "faculties F AE1 K AH0 L T IY0 Z\n"
  "faggot F AE1 G AH0 T\n"
  "failure F EY1 L Y ER0\n"
  "failures F EY1 L Y ER0 Z\n"
  "fairies F EH1 R IY0 Z\n"
  "fairness F EH1 R N AH0 S\n"
  "faithful F EY1 TH F AH0 L\n"
  "faithfully F EY1 TH F AH0 L IY0\n"
  "falcon F AE1 L K AH0 N\n"
  "falcons F AE1 L K AH0 N Z\n"
  "fallen F AA1 L AH0 N\n"
  "falling F AA1 L IH0 NG\n"
  "fallon F AE1 L AH0 N\n"
  "familiar F AH0 M IH1 L Y ER0\n"
  "familiarity F AH0 M IH2 L Y EH1 R AH0 T IY0\n"
  "families F AE1 M AH0 L IY0 Z\n"
  "family F AE1 M AH0 L IY0\n"
  "famine F AE1 M AH0 N\n"
  "famous F EY1 M AH0 S\n"
  "famously F EY1 M AH0 S L IY0\n"
  "fantasies F AE1 N T AH0 S IY0 Z\n"
  "fantasy F AE1 N T AH0 S IY0\n"
  "farmhouse F AA1 R M HH AW2 S\n"
  "farrell F EH1 R IH0 L\n"
  "fascinated F AE1 S AH0 N EY2 T AH0 D\n"
  "fascinating F AE1 S AH0 N EY2 T IH0 NG\n"
  "fascination F AE2 S AH0 N EY1 SH AH0 N\n"
  "fascism F AE1 SH IH2 Z AH0 M\n"
  "fascist F AE1 SH IH0 S T\n"
  "fascists F AE1 SH IH0 S T S\n"
  "fashion F AE1 SH AH0 N\n"
  "fashionable F AE1 SH AH0 N AH0 B AH0 L\n"
  "fashioned F AE1 SH AH0 N D\n"
  "fastest F AE1 S T AH0 S T\n"
  "fatal F EY1 T AH0 L\n"
  "fatalities F AH0 T AE1 L IH0 T IY0 Z\n"
  "fatally F EY1 T AH0 L IY0\n"
  "father F AA1 DH ER0\n"
  "fathers F AA1 DH ER0 Z\n"
  "fathom F AE1 DH AH0 M\n"
  "fatigue F AH0 T IY1 G\n"
  "faulkner F AO1 K N ER0\n"
  "fauna F AO1 N AH0\n"
  "favor F EY1 V ER0\n"
  "favorable F EY1 V ER0 AH0 B AH0 L\n"
  "favored F EY1 V ER0 D\n"
  "favorite F EY1 V ER0 IH0 T\n"
  "favorites F EY1 V ER0 IH0 T S\n"
  "favors F EY1 V ER0 Z\n"
  "favour F EY1 V ER0\n"
  "favourite F EY1 V ER0 IH0 T\n"
  "favours F EY1 V ER0 Z\n"
  "fbi EH1 F B IY1 AY1\n"
  "fcc EH2 F S IY2 S IY1\n"
  "fda EH2 F D IY2 EY1\n"
  "fe F EY1\n"
  "fear F IH1 R\n"
  "feared F IH1 R D\n"
  "fearful F IH1 R F AH0 L\n"
  "fearing F IH1 R IH0 NG\n"
  "fearless F IH1 R L AH0 S\n"
  "fears F IH1 R Z\n"
  "feasibility F IY2 Z AH0 B IH1 L AH0 T IY0\n"
  "feasible F IY1 Z AH0 B AH0 L\n"
  "feather F EH1 DH ER0\n"
  "feathers F EH1 DH ER0 Z\n"
  "feb F EH1 B Y AH0 W EH2 R IY0\n"
  "february F EH1 B Y AH0 W EH2 R IY0\n"
  "federation F EH2 D ER0 EY1 SH AH0 N\n"
  "felicity F IH0 L IH1 S AH0 T IY0\n"
  "felipe F AH0 L IY1 P\n"
  "felix F IY1 L IH0 K S\n"
  "fella F EH1 L AH0\n"
  "fellas F EH1 L AH0 S\n"
  "female F IY1 M EY2 L\n"
  "females F IY1 M EY2 L Z\n"
  "feminine F EH1 M AH0 N AH0 N\n"
  "feminism F EH1 M IH0 N IH2 Z AH0 M\n"
  "feminist F EH1 M AH0 N IH0 S T\n"
  "feminists F EH1 M AH0 N IH0 S T S\n"
  "ferguson F ER1 G AH0 S AH0 N\n"
  "fermentation F ER2 M AH0 N T EY1 SH AH0 N\n"
  "fernandez F ER0 N AE1 N D EH0 Z\n"
  "fernando F ER0 N AE1 N D OW0\n"
  "ferrari F ER0 AA1 R IY0\n"
  "ferris F EH1 R IH0 S\n"
  "ferry F EH1 R IY0\n"
  "fertile F ER1 T AH0 L\n"
  "fertilizer F ER1 T AH0 L AY2 Z ER0\n"
  "festivities F EH0 S T IH1 V AH0 T IY0 Z\n"
  "fetal F IY1 T AH0 L\n"
  "fetus F IY1 T AH0 S\n"
  "fever F IY1 V ER0\n"
  "fewer F Y UW1 ER0\n"
  "fi F AY1\n"
  "fiance F IY0 AA1 N S EY2\n"
  "fiancee F IY0 AE1 N S IY0\n"
  "fiasco F IY0 AE1 S K OW0\n"
  "fiat F AY1 AE0 T\n"
  "fibre F AY1 B ER0\n"
  "fidelity F AH0 D EH1 L AH0 T IY0\n"
  "fierce F IH1 R S\n"
  "fiercely F IH1 R S L IY0\n"
  "fiery F AY1 ER0 IY0\n"
  "fiesta F IY0 EH1 S T AH0\n"
  "fifa F IH1 F AA0\n"
  "fifteen F IH0 F T IY1 N\n"
  "fifty F IH1 F T IY0\n"
  "figure F IH1 G Y ER0\n"
  "figured F IH1 G Y ER0 D\n"
  "figures F IH1 G Y ER0 Z\n"
  "figuring F IH1 G Y ER0 IH0 NG\n"
  "fiji F IY1 JH IY0\n"
  "filipino F IH2 L AH0 P IY1 N OW0\n"
  "filmmakers F IH1 L M EY2 K ER0 Z\n"
  "filtered F IH1 L T ER0 D\n"
  "filtering F IH1 L T ER0 IH0 NG\n"
  "final F AY1 N AH0 L\n"
  "finale F AH0 N AE1 L IY0\n"
  "finalist F AY1 N AH0 L IH0 S T\n"
  "finalists F AY1 N AH0 L IH0 S T S\n"
  "finalized F AY1 N AH0 L AY2 Z D\n"
  "finally F AY1 N AH0 L IY0\n"
  "finals F AY1 N AH0 L Z\n"
  "finest F AY1 N AH0 S T\n"
  "finish F IH1 N IH0 SH\n"
  "finite F AY1 N AY2 T\n"
  "fiona F IY0 OW1 N AH0\n"
  "firearm F AY1 ER0 AA2 R M\n"
  "firearms F AY1 ER0 AA2 R M Z\n"
  "fired F AY1 ER0 D\n"
  "firefighter F AY1 R F AY2 T ER0\n"
  "firefighters F AY1 ER0 F AY2 T ER0 Z\n"
  "firefox F AY1 ER0 F AO2 K S\n"
  "fireplace F AY1 ER0 P L EY2 S\n"
  "firepower F AY1 R P AW2 ER0\n"
  "fireworks F AY1 R W ER2 K S\n"
  "firsthand F ER0 S T HH AE1 N D\n"
  "fischer F IH1 SH ER0\n"
  "fisheries F IH1 SH ER0 IY0 Z\n"
  "fishermen F IH1 SH ER0 M IH0 N\n"
  "fitness F IH1 T N AH0 S\n"
  "fitted F IH1 T AH0 D\n"
  "fitz F IH1 T S\n"
  "fitzgerald F IH0 T S JH EH1 R AH0 L D\n"
  "fitzpatrick F IH2 T S P AE1 T R IH0 K\n"
  "five F AY1 V\n"
  "fixed F IH1 K S T\n"
  "fixes F IH1 K S IH0 Z\n"
  "fixing F IH1 K S IH0 NG\n"
  "flattened F L AE1 T AH0 N D\n"
  "flattering F L AE1 T ER0 IH0 NG\n"
  "flavor F L EY1 V ER0\n"
  "flavored F L EY1 V ER0 D\n"
  "flavors F L EY1 V ER0 Z\n"
  "flawless F L AO1 L AH0 S\n"
  "fleming F L EH1 M IH0 NG\n"
  "flexibility F L EH2 K S AH0 B IH1 L AH0 T IY0\n"
  "flexible F L EH1 K S AH0 B AH0 L\n"
  "flickr F L IH1 K ER0\n"
  "flood F L AH1 D\n"
  "flooded F L AH1 D AH0 D\n"
  "flooding F L AH1 D IH0 NG\n"
  "floods F L AH1 D Z\n"
  "flora F L AO1 R AH0\n"
  "florence F L AO1 R AH0 N S\n"
  "flores F L AO1 R EH2 Z\n"
  "florida F L AO1 R AH0 D AH0\n"
  "flour F L AW1 ER0\n"
  "flourish F L ER1 IH0 SH\n"
  "flourished F L ER1 IH0 SH T\n"
  "flourishing F L ER1 IH0 SH IH0 NG\n"
  "flower F L AW1 ER0\n"
  "flowering F L AW1 ER0 IH0 NG\n"
  "flowers F L AW1 ER0 Z\n"
  "fluent F L UW1 AH0 N T\n"
  "fluorescent F L UH2 R EH1 S AH0 N T\n"
  "fluoride F L UH1 R AY2 D\n"
  "fm EH1 F EH1 M\n"
  "focal F OW1 K AH0 L\n"
  "focus F OW1 K AH0 S\n"
  "focused F OW1 K AH0 S T\n"
  "focuses F OW1 K AH0 S IH0 Z\n"
  "focusing F OW1 K AH0 S IH0 NG\n"
  "foley F OW1 L IY0\n"
  "foliage F OW1 L IH0 JH\n"
  "folk F OW1 K\n"
  "folklore F OW1 K L AO2 R\n"
  "folks F OW1 K S\n"
  "fond F AA1 N D\n"
  "font F AA1 N T\n"
  "food F UW1 D\n"
  "foods F UW1 D Z\n"
  "foot F UH1 T\n"
  "footage F UH1 T IH0 JH\n"
  "football F UH1 T B AO2 L\n"
  "footed F UH1 T IH0 D\n"
  "footing F UH1 T IH0 NG\n"
  "footprint F UH1 T P R IH2 N T\n"
  "footprints F UH1 T P R IH2 N T S\n"
  "footsteps F UH1 T S T EH2 P S\n"
  "footwear F UH1 T W EH2 R\n"
  "forbid F ER0 B IH1 D\n"
  "forbidden F AO1 R B IH0 D AH0 N\n"
  "forcefully F AO1 R S F AH0 L IY0\n"
  "forcibly F AO1 R S AH0 B L IY0\n"
  "forearm F AO0 R AA1 R M\n"
  "forecast F AO1 R K AE2 S T\n"
  "forecasting F AO1 R K AE2 S T IH0 NG\n"
  "forecasts F AO0 R K AE1 S T S\n"
  "foreclosure F AO0 R K L OW1 ZH ER0\n"
  "forefront F AO1 R F R AH2 N T\n"
  "foreground F AO1 R G R AW2 N D\n"
  "forehead F AO1 R HH EH0 D\n"
  "foreign F AO1 R AH0 N\n"
  "foreigner F AO1 R AH0 N ER0\n"
  "foreigners F AO1 R AH0 N ER0 Z\n"
  "foreman F AO1 R M AH0 N\n"
  "foremost F AO1 R M OW2 S T\n"
  "foreseeable F AO0 R S IY1 AH0 B AH0 L\n"
  "forest F AO1 R AH0 S T\n"
  "forestry F AO1 R AH0 S T R IY0\n"
  "forests F AO1 R AH0 S T S\n"
  "forever F ER0 EH1 V ER0\n"
  "forfeit F AO1 R F IH0 T\n"
  "forgiven F ER0 G IH1 V AH0 N\n"
  "forgiveness F ER0 G IH1 V N AH0 S\n"
  "forgotten F ER0 G AA1 T AH0 N\n"
  "formative F AO1 R M AH0 T IH0 V\n"
  "formula F AO1 R M Y AH0 L AH0\n"
  "formulas F AO1 R M Y AH0 L AH0 Z\n"
  "formulated F AO1 R M Y AH0 L EY2 T AH0 D\n"
  "forrest F AO1 R AH0 S T\n"
  "forthcoming F AO1 R TH K AH1 M IH0 NG\n"
  "fortified F AO1 R T AH0 F AY2 D\n"
  "fortress F AO1 R T R AH0 S\n"
  "fortunate F AO1 R CH AH0 N AH0 T\n"
  "fortunately F AO1 R CH AH0 N AH0 T L IY0\n"
  "fortune F AO1 R CH AH0 N\n"
  "fortunes F AO1 R CH AH0 N Z\n"
  "forty F AO1 R T IY0\n"
  "forward F AO1 R W ER0 D\n"
  "forwarded F AO1 R W ER0 D IH0 D\n"
  "forwards F AO1 R W ER0 D Z\n"
  "fossil F AA1 S AH0 L\n"
  "fossils F AA1 S AH0 L Z\n"
  "fostering F AA1 S T ER0 IH0 NG\n"
  "fountain F AW1 N T AH0 N\n"
  "fountains F AW1 N T AH0 N Z\n"
  "four F AO1 R\n"
  "fourteen F AO1 R T IY1 N\n"
  "fowler F AW1 L ER0\n"
  "foxes F AA1 K S AH0 Z\n"
  "foxtrot F AA1 K S T R AA2 T\n"
  "fragile F R AE1 JH AH0 L\n"
  "fragment F R AE1 G M AH0 N T\n"
  "fragmented F R AE1 G M AH0 N T IH0 D\n"
  "fragments F R AE1 G M AH0 N T S\n"
  "fragrance F R EY1 G R AH0 N S\n"
  "framework F R EY1 M W ER2 K\n"
  "frameworks F R EY1 M W ER2 K S\n"
  "frances F R AE1 N S IH0 S\n"
  "francesca F R AE0 N CH EH1 S K AH0\n"
  "francesco F R AE0 N CH EH1 S K OW0\n"
  "franco F R AE1 NG K OW0\n"
  "francois F R AA0 N S W AA1\n"
  "francs F R AE1 NG K S\n"
  "frankenstein F R AE1 NG K AH0 N S T AY2 N\n"
  "fraser F R EY1 Z ER0\n"
  "fraternity F R AH0 T ER1 N AH0 T IY0\n"
  "fraudulent F R AO1 JH AH0 L AH0 N T\n"
  "frederick F R EH1 D R IH0 K\n"
  "freeman F R IY1 M AH0 N\n"
  "freestyle F R IY1 S T AY2 L\n"
  "frequencies F R IY1 K W AH0 N S IY0 Z\n"
  "frequency F R IY1 K W AH0 N S IY0\n"
  "frequent F R IY1 K W AH0 N T\n"
  "frequently F R IY1 K W AH0 N T L IY0\n"
  "freshman F R EH1 SH M AH0 N\n"
  "freshmen F R EH1 SH M IH0 N\n"
  "freshwater F R EH1 SH W AO2 T ER0\n"
  "fresno F R EH1 Z N OW0\n"
  "freud F R OY1 D\n"
  "friday F R AY1 D IY0\n"
  "fridays F R AY1 D IY0 Z\n"
  "friedman F R IY1 D M AH0 N\n"
  "friedrich F R IY1 D R IH0 K\n"
  "friend F R EH1 N D\n"
  "friendly F R EH1 N D L IY0\n"
  "friends F R EH1 N D Z\n"
  "friendship F R EH1 N D SH IH0 P\n"
  "friendships F R EH1 N D SH IH0 P S\n"
  "frightened F R AY1 T AH0 N D\n"
  "frightening F R AY1 T AH0 N IH0 NG\n"
  "fringe F R IH1 N JH\n"
  "fritz F R IH1 T S\n"
  "from F R AH1 M\n"
  "frontier F R AH0 N T IH1 R\n"
  "frontiers F R AH0 N T IH1 R Z\n"
  "frontline F R AH1 N T L AY2 N\n"
  "frost F R AO1 S T\n"
  "frown F R AW1 N\n"
  "frozen F R OW1 Z AH0 N\n"
  "fruit F R UW1 T\n"
  "fruitful F R UW1 T F AH0 L\n"
  "fruits F R UW1 T S\n"
  "fruity F R UW1 T IY0\n"
  "frustrated F R AH1 S T R EY2 T AH0 D\n"
  "frustration F R AH0 S T R EY1 SH AH0 N\n"
  "frustrations F R AH0 S T R EY1 SH AH0 N Z\n"
  "fu F UW1\n"
  "fuel F Y UW1 AH0 L\n"
  "fueled F Y UW1 AH0 L D\n"
  "fuels F Y UW1 AH0 L Z\n"
  "fukushima F UW0 K UW0 SH IY1 M AH0\n"
  "fulfillment F UH0 L F IH1 L M AH0 N T\n"
  "fullest F UH1 L AH0 S T\n"
  "function F AH1 NG K SH AH0 N\n"
  "functional F AH1 NG K SH AH0 N AH0 L\n"
  "functionality F AH2 NG K SH AH0 N AE1 L IH0 T IY0\n"
  "functioning F AH1 NG K SH AH0 N IH0 NG\n"
  "functions F AH1 NG K SH AH0 N Z\n"
  "fundamental F AH2 N D AH0 M EH1 N T AH0 L\n"
  "fundamentally F AH2 N D AH0 M EH1 N T AH0 L IY0\n"
  "fundamentals F AH2 N D AH0 M EH1 N T AH0 L Z\n"
  "fundraising F AH1 N D R EY2 S IH0 NG\n"
  "fungi F AH1 N JH AY0\n"
  "funnel F AH1 N AH0 L\n"
  "funniest F AH1 N IY0 AH0 S T\n"
  "furious F Y UH1 R IY0 AH0 S\n"
  "furnace F ER1 N AH0 S\n"
  "fury F Y UH1 R IY0\n"
  "fusotto F Y UW1 S AA2 T OW0\n"
  "futile F Y UW1 T AH0 L\n"
  "futuristic F Y UW2 CH ER0 IH1 S T IH0 K\n"
  "fyi F AO1 R Y AO1 R IH2 N F ER0 M EY1 SH AH0 N\n"
  "g JH IY1\n"
  "ga G AA1\n"
  "gabriel G EY1 B R IY0 AH0 L\n"
  "gabrielle G AE1 B R IY0 EH0 L\n"
  "gadget G AE1 JH AH0 T\n"
  "gadgets G AE1 JH AH0 T S\n"
  "gaga G AA1 G AH2\n"
  "gala G AE1 L AH0\n"
  "galactic G AH0 L AE1 K T IH0 K\n"
  "galaxies G AE1 L AH0 K S IY0 Z\n"
  "galaxy G AE1 L AH0 K S IY0\n"
  "gallagher G AE1 L AH0 G ER0\n"
  "galleries G AE1 L ER0 IY0 Z\n"
  "gallery G AE1 L ER0 IY0\n"
  "gallon G AE1 L AH0 N\n"
  "gallons G AE1 L AH0 N Z\n"
  "galloway G AE1 L OW0 W EY2\n"
  "gals G AE1 L Z\n"
  "gameplay G EY1 M P L EY2\n"
  "gamers G EY1 M ER0 Z\n"
  "gamma G AE1 M AH0\n"
  "gandhi G AA1 N D IY0\n"
  "gao G AW1\n"
  "garage G ER0 AA1 ZH\n"
  "garcia G AA2 R S IY1 AH0\n"
  "garden G AA1 R D AH0 N\n"
  "gardener G AA1 R D AH0 N ER0\n"
  "gardeners G AA1 R D AH0 N ER0 Z\n"
  "gardening G AA1 R D AH0 N IH0 NG\n"
  "gardens G AA1 R D AH0 N Z\n"
  "gareth G EH1 R IH0 TH\n"
  "garland G AA1 R L AH0 N D\n"
  "garment G AA1 R M AH0 N T\n"
  "garments G AA1 R M AH0 N T S\n"
  "garnered G AA1 R N ER0 D\n"
  "garrett G AE1 R IH0 T\n"
  "garrison G AE1 R IH0 S AH0 N\n"
  "gary G EH1 R IY0\n"
  "gas G AE1 S\n"
  "gases G AE1 S AH0 Z\n"
  "gasoline G AE1 S AH0 L IY2 N\n"
  "gastrointestinal G AE2 S T R OW0 IH0 N T EH1 S T AH0 N AH0 L\n"
  "gateway G EY1 T W EY2\n"
  "gauge G EY1 JH\n"
  "gays G EY1 Z\n"
  "gaza G AA1 Z AH0\n"
  "gazette G AH0 Z EH1 T\n"
  "gdp G IY1 D IY1 P IY1\n"
  "gear G IH1 R\n"
  "geared G IH1 R D\n"
  "gearing G IH1 R IH0 NG\n"
  "gears G IH1 R Z\n"
  "gee JH IY1\n"
  "geek G IY1 K\n"
  "geeks G IY1 K S\n"
  "geese G IY1 S\n"
  "gemini JH EH1 M AH0 N AY2\n"
  "gemma JH EH1 M AH0\n"
  "genealogy JH IY2 N IY0 AA1 L AH0 JH IY0\n"
  "genera JH EH1 N ER0 AH0\n"
  "generalized JH EH1 N ER0 AH0 L AY2 Z D\n"
  "generation JH EH2 N ER0 EY1 SH AH0 N\n"
  "generator JH EH1 N ER0 EY2 T ER0\n"
  "generators JH EH1 N ER0 EY2 T ER0 Z\n"
  "generic JH AH0 N EH1 R IH0 K\n"
  "generosity JH EH2 N ER0 AA1 S AH0 T IY0\n"
  "genesis JH EH1 N AH0 S AH0 S\n"
  "genetic JH AH0 N EH1 T IH0 K\n"
  "genetically JH AH0 N EH1 T IH0 K L IY0\n"
  "genetics JH AH0 N EH1 T IH0 K S\n"
  "geneva JH AH0 N IY1 V AH0\n"
  "genie JH IY1 N IY0\n"
  "genital JH EH1 N AH0 T AH0 L\n"
  "genius JH IY1 N Y AH0 S\n"
  "genocide JH EH1 N AH0 S AY2 D\n"
  "genome JH IY1 N OW2 M\n"
  "genre ZH AA1 N R AH0\n"
  "genres ZH AA1 N R AH0 Z\n"
  "gentleman JH EH1 N T AH0 L M AH0 N\n"
  "gentlemen JH EH1 N T AH0 L M IH0 N\n"
  "genuine JH EH1 N Y AH0 W AH0 N\n"
  "genuinely JH EH1 N Y AH0 W AH0 N L IY0\n"
  "genus JH IY1 N AH0 S\n"
  "geoff JH EH1 F\n"
  "geoffrey JH EH1 F R IY0\n"
  "geographic JH IY2 AH0 G R AE1 F IH0 K\n"
  "geographical JH IY2 AH0 G R AE1 F IH0 K AH0 L\n"
  "geographically JH IY2 AH0 G R AE1 F IH0 K AH0 L IY0\n"
  "geography JH IY0 AA1 G R AH0 F IY0\n"
  "geologic JH IY2 AH0 L AA1 JH IH0 K\n"
  "geological JH IY2 AH0 L AA1 JH IH0 K AH0 L\n"
  "geology JH IY0 AA1 L AH0 JH IY0\n"
  "geometric JH IY2 AH0 M EH1 T R IH0 K\n"
  "geometry JH IY0 AA1 M AH0 T R IY0\n"
  "george JH AO1 R JH\n"
  "georges JH AO1 R JH AH0 Z\n"
  "georgetown JH AO1 R JH T AW2 N\n"
  "georgia JH AO1 R JH AH0\n"
  "georgian JH AO1 R JH AH0 N\n"
  "gerald JH EH1 R AH0 L D\n"
  "gerard JH ER0 AA1 R D\n"
  "germain JH ER0 M EY1 N\n"
  "german JH ER1 M AH0 N\n"
  "germans JH ER1 M AH0 N Z\n"
  "germany JH ER1 M AH0 N IY0\n"
  "gerry JH EH1 R IY0\n"
  "gertrude G ER1 T R UW0 D\n"
  "ghana G AE1 N AH0\n"
  "ghetto G EH1 T OW0\n"
  "ghost G OW1 S T\n"
  "ghosts G OW1 S T S\n"
  "giant JH AY1 AH0 N T\n"
  "giants JH AY1 AH0 N T S\n"
  "gibraltar JH IH0 B R AO1 L T ER0\n"
  "gigahertz G IH1 G AH0 HH ER2 T S\n"
  "gigantic JH AY0 G AE1 N T IH0 K\n"
  "gilded G IH1 L D IH0 D\n"
  "giles JH AY1 L Z\n"
  "gillespie G AH0 L EH1 S P IY0\n"
  "gillian JH IH1 L IY0 AH0 N\n"
  "gimme G IH1 M IY0\n"
  "gin JH IH1 N\n"
  "gina JH IY1 N AH0\n"
  "ginger JH IH1 N JH ER0\n"
  "giovanni JH IY2 OW0 V AA1 N IY0\n"
  "giraffe JH ER0 AE1 F\n"
  "girlfriend G ER1 L F R EH2 N D\n"
  "girlfriends G ER1 L F R EH2 N D Z\n"
  "giveaway G IH1 V AH0 W EY2\n"
  "given G IH1 V AH0 N\n"
  "glacier G L EY1 SH ER0\n"
  "glaciers G L EY1 SH ER0 Z\n"
  "glamorous G L AE1 M ER0 AH0 S\n"
  "glamour G L AE1 M ER0\n"
  "global G L OW1 B AH0 L\n"
  "globalization G L OW2 B AH0 L IH0 Z EY1 SH AH0 N\n"
  "globally G L OW1 B AH0 L IY0\n"
  "gloria G L AO1 R IY0 AH0\n"
  "glorious G L AO1 R IY0 AH0 S\n"
  "glossy G L AO1 S IY0\n"
  "gloucester G L AA1 S T ER0\n"
  "glucose G L UW1 K OW2 S\n"
  "gluten G L UW1 T AH0 N\n"
  "gm JH IY2 EH1 M\n"
  "gmail JH IY1 M EY2 L\n"
  "goa G OW1 AH0\n"
  "goddamn G AA1 D D AE2 M\n"
  "goddard G AA1 D ER0 D\n"
  "goddess G AA1 D AH0 S\n"
  "godfather G AA1 D F AA2 DH ER0\n"
  "godzilla G AA2 D Z IH1 L AH0\n"
  "golden G OW1 L D AH0 N\n"
  "goldman G OW1 L D M AH0 N\n"
  "golf G AA1 L F\n"
  "gomez G OW1 M EH0 Z\n"
  "gone G AO1 N\n"
  "gonna G AA1 N AH0\n"
  "gonzalez G AA0 N Z AA1 L AH0 Z\n"
  "goodbye G UH2 D B AY1\n"
  "goodies G UH1 D IY0 Z\n"
  "goodman G UH1 D M AH0 N\n"
  "goodness G UH1 D N AH0 S\n"
  "goose G UW1 S\n"
  "gorgeous G AO1 R JH AH0 S\n"
  "gorilla G ER0 IH1 L AH0\n"
  "gospel G AA1 S P AH0 L\n"
  "gospels G AA1 S P AH0 L Z\n"
  "gossip G AA1 S AH0 P\n"
  "gotcha G AA1 CH AH0\n"
  "gotham G AA1 TH AH0 M\n"
  "gotta G AA1 T AH0\n"
  "gotten G AA1 T AH0 N\n"
  "gould G UW1 L D\n"
  "gourmet G UH1 R M EY2\n"
  "governance G AH1 V ER0 N AH0 N S\n"
  "government G AH1 V ER0 M AH0 N T\n"
  "governments G AH1 V ER0 M AH0 N T S\n"
  "gown G AW1 N\n"
  "gowns G AW1 N Z\n"
  "gps G IY1 P IY0 EH1 S\n"
  "graceful G R EY1 S F AH0 L\n"
  "graders G R EY1 D ER0 Z\n"
  "gradient G R EY1 D IY0 AH0 N T\n"
  "graeme G R EY1 M\n"
  "graffiti G R AH0 F IY1 T IY0\n"
  "graham G R EY1 AH0 M\n"
  "grammatical G R AH0 M AE1 T AH0 K AH0 L\n"
  "grandchildren G R AE1 N CH IH2 L D R AH0 N\n"
  "grandfather G R AE1 N D F AA2 DH ER0\n"
  "grandma G R AE1 N D M AA0\n"
  "grandmother G R AE1 N D M AH2 DH ER0\n"
  "grandpa G R AE1 N D P AA2\n"
  "grandparents G R AE1 N D P EH2 R AH0 N T S\n"
  "grandson G R AE1 N D S AH2 N\n"
  "granite G R AE1 N AH0 T\n"
  "gras G R AE1 S\n"
  "grateful G R EY1 T F AH0 L\n"
  "gratification G R AE2 T AH0 F AH0 K EY1 SH AH0 N\n"
  "gratitude G R AE1 T AH0 T UW2 D\n"
  "gravel G R AE1 V AH0 L\n"
  "graveyard G R EY1 V Y AA2 R D\n"
  "grease G R IY1 S\n"
  "greatest G R EY1 T AH0 S T\n"
  "greatness G R EY1 T N AH0 S\n"
  "greenhouse G R IY1 N HH AW2 S\n"
  "gregory G R EH1 G ER0 IY0\n"
  "grenade G R AH0 N EY1 D\n"
  "grenades G R AH0 N EY1 D Z\n"
  "grey G R EY1\n"
  "grievances G R IY1 V AH0 N S AH0 Z\n"
  "groceries G R OW1 S ER0 IY0 Z\n"
  "grocery G R OW1 S ER0 IY0\n"
  "gross G R OW1 S\n"
  "grossly G R OW1 S L IY0\n"
  "grotesque G R OW0 T EH1 S K\n"
  "groundbreaking G R AW1 N D B R EY2 K IH0 NG\n"
  "grove G R OW1 V\n"
  "groves G R OW1 V Z\n"
  "gruesome G R UW1 S AH0 M\n"
  "gu G UW1\n"
  "guam G W AA1 M\n"
  "guangzhou G W AE1 NG Z UW2\n"
  "guantanamo G W AA2 N T AA1 N AH0 M OW2\n"
  "guarantee G EH2 R AH0 N T IY1\n"
  "guaranteed G EH2 R AH0 N T IY1 D\n"
  "guarantees G EH2 R AH0 N T IY1 Z\n"
  "guardian G AA1 R D IY0 AH0 N\n"
  "guardians G AA1 R D IY0 AH0 N Z\n"
  "guatemala G W AA2 T AH0 M AA1 L AH0\n"
  "gucci G UW1 CH IY0\n"
  "guerrilla G ER0 IH1 L AH0\n"
  "guidance G AY1 D AH0 N S\n"
  "guideline G AY1 D L AY2 N\n"
  "guidelines G AY1 D L AY2 N Z\n"
  "guild G IH1 L D\n"
  "guinea G IH1 N IY0\n"
  "guineas G IH1 N IY0 Z\n"
  "guinness G IH1 N AH0 S\n"
  "guitar G IH0 T AA1 R\n"
  "guitarist G IH2 T AA1 R IH0 S T\n"
  "gujarat G Y UW2 JH ER0 AE1 T\n"
  "gunman G AH1 N M AH0 N\n"
  "gupta G UH1 P T AH0\n"
  "guru G UW1 R UW2\n"
  "gutted G AH1 T IH0 D\n"
  "guy G AY1\n"
  "guyana G AY2 AA1 N AH0\n"
  "guys G AY1 Z\n"
  "gypsy JH IH1 P S IY0\n"
  "h EY1 CH\n"
  "ha HH AA1\n"
  "habit HH AE1 B AH0 T\n"
  "habitat HH AE1 B AH0 T AE2 T\n"
  "habitats HH AE1 B AH0 T AE2 T S\n"
  "habits HH AE1 B AH0 T S\n"
  "hague HH EY1 G\n"
  "hah HH AA1\n"
  "haircut HH EH1 R K AH2 T\n"
  "hairstyle HH EH1 R S T AY2 L\n"
  "haiti HH EY1 T IY0\n"
  "haitian HH EY1 SH AH0 N\n"
  "haley HH EY1 L IY0\n"
  "half HH AE1 F\n"
  "halftime HH AE1 F T AY2 M\n"
  "halfway HH AE1 F W EY1\n"
  "hallelujah HH AE2 L AH0 L UW1 Y AH0\n"
  "hallmark HH AA1 L M AA2 R K\n"
  "halloween HH AE2 L AH0 W IY1 N\n"
  "hallucinations HH AH0 L UW2 S AH0 N EY1 SH AH0 N Z\n"
  "halo HH EY1 L OW0\n"
  "halves HH AE1 V Z\n"
  "hamas HH AA2 M AA1 S\n"
  "hamburger HH AE1 M B ER0 G ER0\n"
  "hamilton HH AE1 M AH0 L T AH0 N\n"
  "hamlet HH AE1 M L AH0 T\n"
  "hammered HH AE1 M ER0 D\n"
  "hammond HH AE1 M AH0 N D\n"
  "hampered HH AE1 M P ER0 D\n"
  "hampshire HH AE1 M P SH ER0\n"
  "handgun HH AE1 N D G AH2 N\n"
  "handicap HH AE1 N D IY0 K AE2 P\n"
  "handicapped HH AE1 N D IY0 K AE2 P T\n"
  "handsome HH AE1 N S AH0 M\n"
  "handwritten HH AE1 N D R IH2 T AH0 N\n"
  "hangar HH AE1 NG ER0\n"
  "hanged HH AE1 NG D\n"
  "hanging HH AE1 NG IH0 NG\n"
  "hangover HH AE1 NG OW2 V ER0\n"
  "hanna HH AE1 N AH0\n"
  "hannah HH AE1 N AH0\n"
  "hanover HH AE1 N OW0 V ER0\n"
  "hansen HH AE1 N S AH0 N\n"
  "happen HH AE1 P AH0 N\n"
  "happened HH AE1 P AH0 N D\n"
  "happening HH AE1 P AH0 N IH0 NG\n"
  "happens HH AE1 P AH0 N Z\n"
  "happiest HH AE1 P IY0 AH0 S T\n"
  "happily HH AE1 P AH0 L IY0\n"
  "happiness HH AE1 P IY0 N AH0 S\n"
  "hara HH EH1 R AH0\n"
  "harass HH ER0 AE1 S\n"
  "harassed HH ER0 AE1 S T\n"
  "harassing HH ER0 AE1 S IH0 NG\n"
  "harassment HH ER0 AE1 S M AH0 N T\n"
  "harbour HH AA1 R B ER0\n"
  "hardcover HH AA1 R D K AH2 V ER0\n"
  "harden HH AA1 R D AH0 N\n"
  "hardened HH AA1 R D AH0 N D\n"
  "hardest HH AA1 R D AH0 S T\n"
  "hardware HH AA1 R D W EH2 R\n"
  "hardworking HH AA1 R D W ER2 K IH0 NG\n"
  "harlem HH AA1 R L AH0 M\n"
  "harmful HH AA1 R M F AH0 L\n"
  "harmless HH AA1 R M L AH0 S\n"
  "harmony HH AA1 R M AH0 N IY0\n"
  "harness HH AA1 R N AH0 S\n"
  "harold HH EH1 R AH0 L D\n"
  "harriet HH EH1 R IY0 AH0 T\n"
  "harrington HH EH1 R IH0 NG T AH0 N\n"
  "harris HH EH1 R IH0 S\n"
  "harrison HH EH1 R IH0 S AH0 N\n"
  "harry HH EH1 R IY0\n"
  "hartford HH AA1 R T F ER0 D\n"
  "harvard HH AA1 R V ER0 D\n"
  "harvest HH AA1 R V AH0 S T\n"
  "harvested HH AA1 R V AH0 S T IH0 D\n"
  "harvesting HH AA1 R V AH0 S T IH0 NG\n"
  "haskell HH AE1 S K AH0 L\n"
  "hassan HH AH0 S AA1 N\n"
  "haste HH EY1 S T\n"
  "hastily HH EY1 S T AH0 L IY0\n"
  "hastings HH EY1 S T IH0 NG Z\n"
  "hasty HH EY1 S T IY0\n"
  "hateful HH EY1 T F AH0 L\n"
  "haters HH EY1 T ER0 Z\n"
  "hatred HH EY1 T R AH0 D\n"
  "havana HH AH0 V AE1 N AH0\n"
  "haven HH EY1 V AH0 N\n"
  "havoc HH AE1 V AH0 K\n"
  "hawaii HH AH0 W AY1 IY2\n"
  "hawaiian HH AH0 W AY1 AH0 N\n"
  "hayden HH EY1 D AH0 N\n"
  "hayes HH EY1 Z\n"
  "hayward HH EY1 W ER0 D\n"
  "hazard HH AE1 Z ER0 D\n"
  "hazardous HH AE1 Z ER0 D AH0 S\n"
  "hazards HH AE1 Z ER0 D Z\n"
  "hazel HH EY1 Z AH0 L\n"
  "hbo EY1 CH B IY0 OW1\n"
  "headache HH EH1 D EY2 K\n"
  "headaches HH EH1 D EY2 K S\n"
  "headed HH EH1 D AH0 D\n"
  "headline HH EH1 D L AY2 N\n"
  "headlines HH EH1 D L AY2 N Z\n"
  "headquartered HH EH1 D K AO2 R T ER0 D\n"
  "health HH EH1 L TH\n"
  "healthcare HH EH1 L TH K EH2 R\n"
  "healthier HH EH1 L TH IY0 ER0\n"
  "healthy HH EH1 L TH IY0\n"
  "heard HH ER1 D\n"
  "heart HH AA1 R T\n"
  "heartbeat HH AA1 R T B IY2 T\n"
  "heartbreak HH AA1 R T B R EY2 K\n"
  "heartbreaking HH AA1 R T B R EY2 K IH0 NG\n"
  "heartbroken HH AA1 R T B R OW2 K AH0 N\n"
  "hearted HH AA1 R T AH0 D\n"
  "heartfelt HH AA1 R T F EH2 L T\n"
  "heartland HH AA1 R T L AE2 N D\n"
  "heartless HH AA1 R T L AH0 S\n"
  "hearts HH AA1 R T S\n"
  "hearty HH AA1 R T IY0\n"
  "heather HH EH1 DH ER0\n"
  "heaven HH EH1 V AH0 N\n"
  "heavenly HH EH1 V AH0 N L IY0\n"
  "heavens HH EH1 V AH0 N Z\n"
  "heavier HH EH1 V IY0 ER0\n"
  "heaviest HH EH1 V IY0 AH0 S T\n"
  "heavily HH EH1 V AH0 L IY0\n"
  "heavy HH EH1 V IY0\n"
  "heavyweight HH EH1 V IY0 W EY2 T\n"
  "hebrew HH IY1 B R UW0\n"
  "hectares HH EH1 K T AA2 R Z\n"
  "hedgehog HH EH1 JH HH AA2 G\n"
  "heidi HH AY1 D IY0\n"
  "height HH AY1 T\n"
  "heightened HH AY1 T AH0 N D\n"
  "heights HH AY1 T S\n"
  "heinous HH EY1 N AH0 S\n"
  "heinrich HH AY1 N R IH0 K\n"
  "heir EH1 R\n"
  "heirs EH1 R Z\n"
  "heist HH AY1 S T\n"
  "helen HH EH1 L AH0 N\n"
  "helena HH EH1 L AH0 N AH0\n"
  "helium HH IY1 L IY0 AH0 M\n"
  "helix HH IY1 L IH0 K S\n"
  "helmet HH EH1 L M AH0 T\n"
  "helmets HH EH1 L M AH0 T S\n"
  "helpful HH EH1 L P F AH0 L\n"
  "helpless HH EH1 L P L AH0 S\n"
  "helsinki HH EH1 L S IH0 NG K IY0\n"
  "hemisphere HH EH1 M IH0 S F IH2 R\n"
  "henri HH EH1 N R IY0\n"
  "hepatitis HH EH2 P AH0 T AY1 T AH0 S\n"
  "herald HH EH1 R AH0 L D\n"
  "herbs ER1 B Z\n"
  "hercules HH ER1 K Y AH0 L IY2 Z\n"
  "hereby HH IH0 R B AY1\n"
  "hereditary HH ER0 EH1 D AH0 T EH2 R IY0\n"
  "herein HH IH0 R IH1 N\n"
  "heresy HH EH1 R AH0 S IY0\n"
  "herman HH ER1 M AH0 N\n"
  "hermes HH ER1 M IY0 Z\n"
  "hermione HH ER0 M IY0 OW1 N IY0\n"
  "hernandez HH ER0 N AE1 N D EH0 Z\n"
  "hero HH IH1 R OW0\n"
  "heroes HH IH1 R OW0 Z\n"
  "heroic HH IH0 R OW1 IH0 K\n"
  "heroin HH EH1 R OW0 AH0 N\n"
  "heroine HH EH1 R OW0 AH0 N\n"
  "heroism HH EH1 R OW0 IH2 Z AH0 M\n"
  "herpes HH ER1 P IY0 Z\n"
  "herrera HH ER0 EH1 R AH0\n"
  "herring HH EH1 R IH0 NG\n"
  "herself HH ER0 S EH1 L F\n"
  "hertz HH EH1 R T S\n"
  "hesitant HH EH1 Z IH0 T AH0 N T\n"
  "hesitate HH EH1 Z AH0 T EY2 T\n"
  "hesitation HH EH2 Z AH0 T EY1 SH AH0 N\n"
  "heterosexual HH EH2 T ER0 OW0 S EH1 K SH AH0 W AH0 L\n"
  "hey HH EY1\n"
  "hezbollah HH EH1 Z B AA0 L AH2\n"
  "hi HH AY1\n"
  "hiatus HH AY0 EY1 T AH0 S\n"
  "hidden HH IH1 D AH0 N\n"
  "hierarchical HH AY2 R AA1 R K AH0 K AH0 L\n"
  "hierarchy HH AY1 ER0 AA2 R K IY0\n"
  "highest HH AY1 AH0 S T\n"
  "highland HH AY1 L AH0 N D\n"
  "highlands HH AY1 L AH0 N D Z\n"
  "highness HH AY1 N AH0 S\n"
  "highs HH AY1 Z\n"
  "highschool HH AY1 S K UW2 L\n"
  "highways HH AY1 W EY2 Z\n"
  "hijacked HH AY1 JH AE2 K T\n"
  "hilarious HH IH0 L EH1 R IY0 AH0 S\n"
  "hilary HH IH1 L ER0 IY0\n"
  "hillary HH IH1 L ER0 IY0\n"
  "hinder HH IH1 N D ER0\n"
  "hindi HH IH1 N D IY0\n"
  "hindu HH IH1 N D UW2\n"
  "hinduism HH IH1 N JH UW0 IH2 Z AH0 M\n"
  "hindus HH IH1 N D UW2 Z\n"
  "hinge HH IH1 N JH\n"
  "hinges HH IH1 N JH IH0 Z\n"
  "hired HH AY1 ER0 D\n"
  "hiroshima HH IH2 R OW0 SH IY1 M AH0\n"
  "historian HH IH0 S T AO1 R IY0 AH0 N\n"
  "historians HH IH0 S T AO1 R IY0 AH0 N Z\n"
  "histories HH IH1 S T ER0 IY0 Z\n"
  "history HH IH1 S T ER0 IY0\n"
  "hitler HH IH1 T L ER0\n"
  "hiv EY1 CH AY1 V IY1\n"
  "hm HH M\n"
  "hmm HH M\n"
  "hmmm HH M\n"
  "hobart HH OW1 B AA2 R T\n"
  "hobbies HH AA1 B IY0 Z\n"
  "hoffman HH AO1 F M AH0 N\n"
  "hogan HH OW1 G AA2 N\n"
  "holden HH OW1 L D AH0 N\n"
  "holidays HH AA1 L AH0 D EY2 Z\n"
  "holiness HH OW1 L IY0 N AH0 S\n"
  "holistic HH OW0 L IH1 S T IH0 K\n"
  "holland HH AA1 L AH0 N D\n"
  "holloway HH AA1 L OW0 W EY2\n"
  "hollywood HH AA1 L IY0 W UH2 D\n"
  "holmes HH OW1 M Z\n"
  "holocaust HH AA1 L AH0 K AO2 S T\n"
  "holt HH OW1 L T\n"
  "holy HH OW1 L IY0\n"
  "homage AA1 M AH0 JH\n"
  "homecoming HH OW1 M K AH2 M IH0 NG\n"
  "homeland HH OW1 M L AE2 N D\n"
  "homeless HH OW1 M L AH0 S\n"
  "homelessness HH OW1 M L AH0 S N AH0 S\n"
  "homemade HH OW1 M M EY1 D\n"
  "homeowners HH OW1 M OW2 N ER0 Z\n"
  "homepage HH OW1 M P EY2 JH\n"
  "homestead HH OW1 M S T EH2 D\n"
  "hometown HH OW1 M T AW2 N\n"
  "homework HH OW1 M W ER2 K\n"
  "homicide HH AA1 M AH0 S AY2 D\n"
  "homo HH OW1 M OW0\n"
  "homophobia HH OW2 M AH0 F OW1 B IY0 AH0\n"
  "homophobic HH OW2 M AH0 F OW1 B IH0 K\n"
  "homosexual HH OW2 M OW0 S EH1 K SH AH2 W AH0 L\n"
  "homosexuality HH OW2 M OW0 S EH2 K SH UW0 AE1 L AH0 T IY2\n"
  "homosexuals HH OW2 M OW0 S EH1 K SH UW2 AH0 L Z\n"
  "honda HH AO1 N D AH0\n"
  "honduras HH AA0 N D UH1 R AH0 S\n"
  "honest AA1 N AH0 S T\n"
  "honestly AA1 N AH0 S T L IY0\n"
  "honesty AA1 N AH0 S T IY0\n"
  "honolulu HH AA2 N AH0 L UW1 L UW0\n"
  "honor AA1 N ER0\n"
  "honorable AA1 N ER0 AH0 B AH0 L\n"
  "honorary AA1 N ER0 EH2 R IY0\n"
  "honored AA1 N ER0 D\n"
  "honoring AA1 N ER0 IH0 NG\n"
  "honors AA1 N ER0 Z\n"
  "honour AA1 N ER0\n"
  "honourable AA1 N ER0 AH0 B AH0 L\n"
  "honoured AA1 N ER0 D\n"
  "hooded HH UH1 D IH0 D\n"
  "hopeful HH OW1 P F AH0 L\n"
  "hopefully HH OW1 P F AH0 L IY0\n"
  "hopeless HH OW1 P L AH0 S\n"
  "horace HH AO1 R AH0 S\n"
  "horizon HH ER0 AY1 Z AH0 N\n"
  "horizons HH ER0 AY1 Z AH0 N Z\n"
  "horizontal HH AO2 R AH0 Z AA1 N T AH0 L\n"
  "horizontally HH AO2 R IH0 Z AA1 N T AH0 L IY0\n"
  "hormonal HH AO1 R M OW2 N AH0 L\n"
  "hornets HH AO1 R N AH0 T S\n"
  "horrible HH AO1 R AH0 B AH0 L\n"
  "horribly HH AO1 R AH0 B L IY0\n"
  "horrid HH AO1 R AH0 D\n"
  "horrified HH AO1 R AH0 F AY2 D\n"
  "horrifying HH AO1 R AH0 F AY2 IH0 NG\n"
  "horseback HH AO1 R S B AE2 K\n"
  "horsepower HH AO1 R S P AW2 ER0\n"
  "hospice HH AA1 S P AH0 S\n"
  "hospitality HH AA2 S P AH0 T AE1 L AH0 T IY0\n"
  "hospitalized HH AA1 S P IH0 T AH0 L AY2 Z D\n"
  "hostages HH AA1 S T AH0 JH AH0 Z\n"
  "hosted HH OW1 S T IH0 D\n"
  "hostel HH AA1 S T AH0 L\n"
  "hostess HH OW1 S T AH0 S\n"
  "hostile HH AA1 S T AH0 L\n"
  "hostilities HH AA0 S T IH1 L AH0 T IY0 Z\n"
  "hostility HH AA0 S T IH1 L AH0 T IY0\n"
  "hosting HH OW1 S T IH0 NG\n"
  "hosts HH OW1 S T S\n"
  "hotel HH OW0 T EH1 L\n"
  "hotels HH OW0 T EH1 L Z\n"
  "hotline HH AA1 T L AY2 N\n"
  "hottest HH AA1 T AH0 S T\n"
  "hourly AW1 R L IY0\n"
  "hours AW1 ER0 Z\n"
  "house HH AW1 S\n"
  "household HH AW1 S HH OW2 L D\n"
  "households HH AW1 S HH OW2 L D Z\n"
  "housekeeper HH AW1 S K IY2 P ER0\n"
  "houses HH AW1 S AH0 Z\n"
  "housewife HH AW1 S W AY2 F\n"
  "housewives HH AW1 S W AY2 V Z\n"
  "houston HH Y UW1 S T AH0 N\n"
  "hovering HH AH1 V ER0 IH0 NG\n"
  "howard HH AW1 ER0 D\n"
  "howell HH AW1 AH0 L\n"
  "howling HH AW1 L IH0 NG\n"
  "hp EY1 CH P IY1\n"
  "hr EY1 CH AA1 R\n"
  "html EY2 CH T IY2 EH2 M EH1 L\n"
  "http EY2 CH T IY2 T IY2 P IY1\n"
  "hu HH UW1\n"
  "huang HH W AE1 NG\n"
  "hubbard HH AH1 B ER0 D\n"
  "hugh HH Y UW1\n"
  "hughes HH Y UW1 Z\n"
  "hulu HH UW1 L UW2\n"
  "human HH Y UW1 M AH0 N\n"
  "humanitarian HH Y UW2 M AE2 N AH0 T EH1 R IY0 AH0 N\n"
  "humanities HH Y UW0 M AE1 N IH0 T IY0 Z\n"
  "humans HH Y UW1 M AH0 N Z\n"
  "humidity HH Y UW0 M IH1 D AH0 T IY0\n"
  "humiliated HH Y UW0 M IH1 L IY0 EY2 T IH0 D\n"
  "humiliating HH Y UW0 M IH1 L IY0 EY2 T IH0 NG\n"
  "humiliation HH Y UW0 M IH2 L IY0 EY1 SH AH0 N\n"
  "humorous HH Y UW1 M ER0 AH0 S\n"
  "humour HH Y UW1 M ER0\n"
  "hundred HH AH1 N D R AH0 D\n"
  "hundreds HH AH1 N D R AH0 D Z\n"
  "hungarian HH AH0 NG G EH1 R IY0 AH0 N\n"
  "hungary HH AH1 NG G ER0 IY0\n"
  "hurricane HH ER1 AH0 K EY2 N\n"
  "hurricanes HH ER1 AH0 K EY2 N Z\n"
  "hurtful HH ER1 T F AH0 L\n"
  "husband HH AH1 Z B AH0 N D\n"
  "husbands HH AH1 Z B AH0 N D Z\n"
  "hussain HH UW0 S EY1 N\n"
  "hussein HH UW0 S EY1 N\n"
  "hustle HH AH1 S AH0 L\n"
  "hybrid HH AY1 B R AH0 D\n"
  "hybrids HH AY1 B R AH0 D Z\n"
  "hyde HH AY1 D\n"
  "hyderabad HH AY0 D EH1 R AH0 B AE2 D\n"
  "hydra HH AY1 D R AH0\n"
  "hydrated HH AY1 D R EY2 T AH0 D\n"
  "hydraulic HH AY0 D R AO1 L IH0 K\n"
  "hydro HH AY1 D R OW2\n"
  "hydrogen HH AY1 D R AH0 JH AH0 N\n"
  "hygiene HH AY1 JH IY2 N\n"
  "hymn HH IH1 M\n"
  "hymns HH IH1 M Z\n"
  "hype HH AY1 P\n"
  "hyped HH AY1 P T\n"
  "hyper HH AY1 P ER0\n"
  "hypertension HH AY2 P ER0 T EH1 N SH AH0 N\n"
  "hypnosis HH IH0 P N OW1 S AH0 S\n"
  "hypocrisy HH IH0 P AA1 K R AH0 S IY0\n"
  "hypocrite HH IH1 P AH0 K R IH2 T\n"
  "hypocritical HH IH2 P AH0 K R IH1 T IH0 K AH0 L\n"
  "hypothesis HH AY0 P AA1 TH AH0 S AH0 S\n"
  "hypothetical HH AY2 P AH0 TH EH1 T AH0 K AH0 L\n"
  "hysteria HH IH0 S T EH1 R IY0 AH0\n"
  "hysterical HH IH0 S T EH1 R IH0 K AH0 L\n"
  "hyun HH AY1 AH0 N\n"
  "hyundai HH Y AH1 N D EY2\n"
  "hz HH ER1 T Z\n"
  "ia IY1 AH0\n"
  "iain IY0 EY1 N\n"
  "ian IY1 AH0 N\n"
  "ibm AY1 B IY2 EH2 M\n"
  "ibn IH1 B AH0 N\n"
  "ibrahim IH2 B R AA0 HH IY1 M\n"
  "iceberg AY1 S B ER0 G\n"
  "iceland AY1 S L AH0 N D\n"
  "icelandic AY0 S L AE1 N D IH0 K\n"
  "icon AY1 K AA0 N\n"
  "iconic AY2 K AA1 N IH0 K\n"
  "icons AY1 K AA2 N Z\n"
  "ida AY1 D AH0\n"
  "idaho AY1 D AH0 HH OW2\n"
  "idea AY0 D IY1 AH0\n"
  "ideal AY0 D IY1 L\n"
  "ideally AY0 D IY1 L IY0\n"
  "ideals AY0 D IY1 L Z\n"
  "ideas AY0 D IY1 AH0 Z\n"
  "identical AY0 D EH1 N T IH0 K AH0 L\n"
  "identifiable AY0 D EH1 N T AH0 F AY2 AH0 B AH0 L\n"
  "identification AY0 D EH2 N T AH0 F AH0 K EY1 SH AH0 N\n"
  "identified AY0 D EH1 N T AH0 F AY2 D\n"
  "identifies AY0 D EH1 N T AH0 F AY2 Z\n"
  "identify AY0 D EH1 N T AH0 F AY2\n"
  "identifying AY0 D EH1 N T AH0 F AY2 IH0 NG\n"
  "identities AY0 D EH1 N T IH0 T IY2 Z\n"
  "identity AY0 D EH1 N T IH0 T IY2\n"
  "ideological AY2 D IY0 AH0 L AA1 JH IH0 K AH0 L\n"
  "ideologies AY2 D IY0 AA1 L AH0 JH IY0 Z\n"
  "ideology AY2 D IY0 AA1 L AH0 JH IY0\n"
  "idiot IH1 D IY2 AH0 T\n"
  "idiotic IH2 D IY0 AA1 T IH0 K\n"
  "idiots IH1 D IY2 AH0 T S\n"
  "idle AY1 D AH0 L\n"
  "idol AY1 D AH0 L\n"
  "idols AY1 D AH0 L Z\n"
  "ids AY1 D IY1 Z\n"
  "ieee AY2 T R IH2 P L AH0 IY1\n"
  "ignorance IH1 G N ER0 AH0 N S\n"
  "ignorant IH1 G N ER0 AH0 N T\n"
  "igor IH2 G AO1 R\n"
  "ikea AY2 K IY1 AH0\n"
  "illegal IH2 L IY1 G AH0 L\n"
  "illegally IH2 L IY1 G AH0 L IY0\n"
  "illegitimate IH2 L IH0 JH IH1 T AH0 M IH0 T\n"
  "illicit IH2 L IH1 S AH0 T\n"
  "illinois IH2 L AH0 N OY1\n"
  "illiterate IH2 L IH1 T ER0 AH0 T\n"
  "illness IH1 L N AH0 S\n"
  "illnesses IH1 L N AH0 S IH0 Z\n"
  "illuminate IH2 L UW1 M IH0 N IH0 T\n"
  "illuminated IH2 L UW1 M AH0 N EY2 T AH0 D\n"
  "illumination IH2 L UW2 M AH0 N EY1 SH AH0 N\n"
  "illustration IH2 L AH0 S T R EY1 SH AH0 N\n"
  "illustrator IH1 L AH0 S T R EY2 T ER0\n"
  "illustrious IH2 L AH1 S T R IY0 AH0 S\n"
  "imagery IH1 M AH0 JH R IY0\n"
  "imaginable IH2 M AE1 JH AH0 N AH0 B AH0 L\n"
  "imaginary IH2 M AE1 JH AH0 N EH2 R IY0\n"
  "imagination IH2 M AE2 JH AH0 N EY1 SH AH0 N\n"
  "imaginative IH2 M AE1 JH AH0 N AH0 T IH0 V\n"
  "imagine IH2 M AE1 JH AH0 N\n"
  "imagined IH2 M AE1 JH AH0 N D\n"
  "imaging IH1 M IH0 JH IH0 NG\n"
  "imagining IH2 M AE1 JH AH0 N IH0 NG\n"
  "imam AY1 M AE0 M\n"
  "imbalance IH0 M B AE1 L AH0 N S\n"
  "imitate IH1 M AH0 T EY2 T\n"
  "imitation IH2 M AH0 T EY1 SH AH0 N\n"
  "immaculate IH2 M AE1 K Y UW0 L IH0 T\n"
  "immature IH2 M AH0 T Y UH1 R\n"
  "immediate IH2 M IY1 D IY2 AH0 T\n"
  "immediately IH2 M IY1 D IY2 AH0 T L IY0\n"
  "immersed IH2 M ER1 S T\n"
  "immersion IH2 M ER1 ZH AH0 N\n"
  "immigrant IH1 M AH0 G R AH0 N T\n"
  "immigrants IH1 M AH0 G R AH0 N T S\n"
  "immigration IH2 M AH0 G R EY1 SH AH0 N\n"
  "imminent IH1 M AH0 N AH0 N T\n"
  "imo AY1 M OW0\n"
  "impairment IH2 M P EH1 R M AH0 N T\n"
  "impeachment IH2 M P IY1 CH M AH0 N T\n"
  "impeccable IH2 M P EH1 K AH0 B AH0 L\n"
  "imperative IH2 M P EH1 R AH0 T IH0 V\n"
  "imperfect IH2 M P ER1 F IH0 K T\n"
  "imperial IH2 M P IH1 R IY0 AH0 L\n"
  "imperialism IH2 M P IH1 R IY0 AH0 L IH2 Z AH0 M\n"
  "impetus IH1 M P AH0 T AH0 S\n"
  "implement IH1 M P L AH0 M AH0 N T\n"
  "implementation IH2 M P L AH0 M EH0 N T EY1 SH AH0 N\n"
  "implemented IH1 M P L AH0 M EH2 N T AH0 D\n"
  "implementing IH1 M P L AH0 M EH2 N T IH0 NG\n"
  "implements IH1 M P L AH0 M AH0 N T S\n"
  "implication IH2 M P L AH0 K EY1 SH AH0 N\n"
  "implications IH2 M P L AH0 K EY1 SH AH0 N Z\n"
  "implicit IH2 M P L IH1 S AH0 T\n"
  "implies IH2 M P L AY1 Z\n"
  "imply IH2 M P L AY1\n"
  "implying IH2 M P L AY1 IH0 NG\n"
  "importance IH2 M P AO1 R T AH0 N S\n"
  "important IH2 M P AO1 R T AH0 N T\n"
  "importantly IH2 M P AO1 R T AH0 N T L IY0\n"
  "impossible IH2 M P AA1 S AH0 B AH0 L\n"
  "impoverished IH2 M P AA1 V R IH0 SH T\n"
  "imprisoned IH2 M P R IH1 Z AH0 N D\n"
  "imprisonment IH2 M P R IH1 Z AH0 N M AH0 N T\n"
  "improper IH2 M P R AA1 P ER0\n"
  "improve IH2 M P R UW1 V\n"
  "improved IH2 M P R UW1 V D\n"
  "improvement IH2 M P R UW1 V M AH0 N T\n"
  "improvements IH2 M P R UW1 V M AH0 N T S\n"
  "improves IH2 M P R UW1 V Z\n"
  "improving IH2 M P R UW1 V IH0 NG\n"
  "improvised IH1 M P R AH0 V AY2 Z D\n"
  "impulsive IH2 M P AH1 L S IH0 V\n"
  "inability IH2 N AH0 B IH1 L IH0 T IY0\n"
  "inaccessible IH2 N AH0 K S EH1 S AH0 B AH0 L\n"
  "inaccurate IH2 N AE1 K Y ER0 AH0 T\n"
  "inadequate IH2 N AE1 D AH0 K W AH0 T\n"
  "inadvertently IH2 N AH0 D V ER1 T AH0 N T L IY0\n"
  "inappropriate IH2 N AH0 P R OW1 P R IY0 IH0 T\n"
  "inaugural IH2 N AO1 G ER0 AH0 L\n"
  "inaugurated IH0 N AO1 G ER0 EY2 T IH0 D\n"
  "inauguration IH0 N AO2 G Y ER0 EY1 SH AH0 N\n"
  "inc IH1 NG K\n"
  "incapable IH2 N K EY1 P AH0 B AH0 L\n"
  "incarceration IH2 N K AA2 R S ER0 EY1 SH AH0 N\n"
  "incidence IH1 N S AH0 D AH0 N S\n"
  "incident IH1 N S AH0 D AH0 N T\n"
  "incidents IH1 N S AH0 D AH0 N T S\n"
  "inclination IH2 N K L AH0 N EY1 SH AH0 N\n"
  "inclined IH2 N K L AY1 N D\n"
  "inclusive IH2 N K L UW1 S IH0 V\n"
  "incompatible IH2 N K AH0 M P AE1 T AH0 B AH0 L\n"
  "incompetence IH2 N K AA1 M P AH0 T AH0 N S\n"
  "incompetent IH2 N K AA1 M P AH0 T AH0 N T\n"
  "incomplete IH2 N K AH0 M P L IY1 T\n"
  "inconsistencies IH2 NG K AA1 N S IH0 S T EH2 N S IY0 Z\n"
  "inconsistent IH2 N K AH0 N S IH1 S T AH0 N T\n"
  "inconvenience IH2 N K AH0 N V IY1 N Y AH0 N S\n"
  "inconvenient IH2 N K AH0 N V IY1 N Y AH0 N T\n"
  "incorporate IH2 N K AO1 R P ER0 EY2 T\n"
  "incorporated IH2 N K AO1 R P ER0 EY2 T IH0 D\n"
  "incorporates IH2 N K AO1 R P ER0 EY2 T S\n"
  "incorporating IH2 N K AO1 R P ER0 EY2 T IH0 NG\n"
  "incorporation IH2 N K AO2 R P ER0 EY1 SH AH0 N\n"
  "incorrect IH2 N K ER0 EH1 K T\n"
  "incorrectly IH2 N K ER0 EH1 K T L IY0\n"
  "increase IH2 N K R IY1 S\n"
  "increased IH2 N K R IY1 S T\n"
  "increases IH0 N K R IY1 S AH0 Z\n"
  "increasing IH2 N K R IY1 S IH0 NG\n"
  "increasingly IH0 N K R IY1 S IH0 NG L IY0\n"
  "incredible IH2 N K R EH1 D AH0 B AH0 L\n"
  "incredibly IH2 N K R EH1 D AH0 B L IY0\n"
  "incremental IH2 N K R AH0 M EH1 N T AH0 L\n"
  "incumbent IH2 N K AH1 M B AH0 N T\n"
  "indefinite IH2 N D EH1 F AH0 N AH0 T\n"
  "indefinitely IH2 N D EH1 F AH0 N AH0 T L IY0\n"
  "independence IH2 N D IH0 P EH1 N D AH0 N S\n"
  "independent IH2 N D IH0 P EH1 N D AH0 N T\n"
  "independently IH2 N D IH0 P EH1 N D AH0 N T L IY0\n"
  "independents IH2 N D IH0 P EH1 N D AH0 N T S\n"
  "indexed IH1 N D EH0 K S T\n"
  "indexes IH1 N D EH0 K S IH0 Z\n"
  "india IH1 N D IY0 AH0\n"
  "indian IH1 N D IY0 AH0 N\n"
  "indiana IH2 N D IY0 AE1 N AH0\n"
  "indianapolis IH2 N D IY0 AH0 N AE1 P AH0 L IH0 S\n"
  "indians IH1 N D IY0 AH0 N Z\n"
  "indicate IH1 N D AH0 K EY2 T\n"
  "indicated IH1 N D AH0 K EY2 T AH0 D\n"
  "indicating IH1 N D AH0 K EY2 T IH0 NG\n"
  "indication IH2 N D AH0 K EY1 SH AH0 N\n"
  "indications IH2 N D AH0 K EY1 SH AH0 N Z\n"
  "indicative IH2 N D IH1 K AH0 T IH0 V\n"
  "indicator IH1 N D AH0 K EY2 T ER0\n"
  "indicators IH1 N D AH0 K EY2 T ER0 Z\n"
  "indices IH1 N D IH0 S IY2 Z\n"
  "indicted IH2 N D AY1 T IH0 D\n"
  "indictment IH2 N D AY1 T M AH0 N T\n"
  "indies IH1 N D IY0 Z\n"
  "indifference IH2 N D IH1 F ER0 AH0 N S\n"
  "indifferent IH2 N D IH1 F R AH0 N T\n"
  "indigenous IH2 N D IH1 JH AH0 N AH0 S\n"
  "indirect IH2 N D ER0 EH1 K T\n"
  "indirectly IH2 N D ER0 EH1 K T L IY2\n"
  "individual IH2 N D AH0 V IH1 JH AH0 W AH0 L\n"
  "individuals IH2 N D AH0 V IH1 JH AH0 W AH0 L Z\n"
  "indonesia IH2 N D OW0 N IY1 ZH AH0\n"
  "indonesian IH2 N D OW0 N IY1 ZH AH0 N\n"
  "induction IH2 N D AH1 K SH AH0 N\n"
  "industrial IH2 N D AH1 S T R IY0 AH0 L\n"
  "industries IH1 N D AH0 S T R IY0 Z\n"
  "industry IH1 N D AH0 S T R IY0\n"
  "ineffective IH2 N IH0 F EH1 K T IH0 V\n"
  "inefficient IH2 N IH0 F IH1 SH AH0 N T\n"
  "ineligible IH2 N EH1 L IH0 JH AH0 B AH0 L\n"
  "inequality IH2 N IH0 K W AA1 L AH0 T IY0\n"
  "inevitable IH2 N EH1 V AH0 T AH0 B AH0 L\n"
  "inevitably IH2 N EH1 V AH0 T AH0 B L IY0\n"
  "inexpensive IH2 N IH0 K S P EH1 N S IH0 V\n"
  "inexperienced IH0 N IH0 K S P IH1 R IY0 AH0 N S T\n"
  "infamous IH1 N F AH0 M AH0 S\n"
  "infancy IH1 N F AH0 N S IY0\n"
  "infant IH1 N F AH0 N T\n"
  "infantry IH1 N F AH0 N T R IY0\n"
  "infants IH1 N F AH0 N T S\n"
  "inference IH1 N F ER0 AH0 N S\n"
  "inferior IH2 N F IH1 R IY0 ER0\n"
  "infinite IH1 N F AH0 N AH0 T\n"
  "infinitely IH1 N F AH0 N AH0 T L IY0\n"
  "infirmary IH0 N F ER1 M ER0 IY0\n"
  "inflammation IH2 N F L AH0 M EY1 SH AH0 N\n"
  "inflammatory IH0 N F L AE1 M AH0 T AO2 R IY0\n"
  "inflatable IH0 N F L EY1 T AH0 B AH0 L\n"
  "influence IH1 N F L UW0 AH0 N S\n"
  "influenced IH1 N F L UW0 AH0 N S T\n"
  "influences IH1 N F L UW2 AH0 N S IH0 Z\n"
  "influencing IH1 N F L UW2 AH0 N S IH0 NG\n"
  "influenza IH2 N F L UW0 EH1 N Z AH0\n"
  "informant IH2 N F AO1 R M AH0 N T\n"
  "informative IH2 N F AO1 R M AH0 T IH0 V\n"
  "infrared IH2 N F R ER0 EH1 D\n"
  "infrastructure IH2 N F R AH0 S T R AH1 K CH ER0\n"
  "infringement IH2 N F R IH1 N JH M AH0 N T\n"
  "ing IH1 NG\n"
  "ingenious IH2 N JH IY1 N Y AH0 S\n"
  "ingram IH1 NG G R AH0 M\n"
  "ingredient IH2 N G R IY1 D IY0 AH0 N T\n"
  "ingredients IH2 N G R IY1 D IY0 AH0 N T S\n"
  "ingrid IH1 NG G R IH0 D\n"
  "inhabit IH2 N HH AE1 B AH0 T\n"
  "inhabitants IH0 N HH AE1 B AH0 T AH0 N T S\n"
  "inhabited IH2 N HH AE1 B AH0 T AH0 D\n"
  "inherent IH0 N HH IH1 R AH0 N T\n"
  "inherently IH0 N HH IH1 R AH0 N T L IY0\n"
  "inherit IH2 N HH EH1 R AH0 T\n"
  "inheritance IH2 N HH EH1 R AH0 T AH0 N S\n"
  "inherited IH2 N HH EH1 R AH0 T IH0 D\n"
  "inhibit IH2 N HH IH1 B AH0 T\n"
  "inhibition IH2 N HH AH0 B IH1 SH AH0 N\n"
  "inhibitor IH2 N HH IH1 B AH0 T ER0\n"
  "inhibitors IH2 N HH IH1 B AH0 T ER0 Z\n"
  "inhuman IH2 N HH Y UW1 M AH0 N\n"
  "initiate IH2 N IH1 SH IY0 EY2 T\n"
  "initiated IH2 N IH1 SH IY0 EY2 T AH0 D\n"
  "initiating IH2 N IH1 SH IY0 EY2 T IH0 NG\n"
  "initiation IH2 N IH2 SH IY0 EY1 SH AH0 N\n"
  "initiative IH2 N IH1 SH AH0 T IH0 V\n"
  "initiatives IH2 N IH1 SH AH0 T IH0 V Z\n"
  "injunction IH2 N JH AH1 NG K SH AH0 N\n"
  "injure IH1 N JH ER0\n"
  "injured IH1 N JH ER0 D\n"
  "injuries IH1 N JH ER0 IY0 Z\n"
  "injuring IH1 N JH ER0 IH0 NG\n"
  "injury IH1 N JH ER0 IY0\n"
  "ink IH1 NG K\n"
  "inner IH1 N ER0\n"
  "innocence IH1 N AH0 S AH0 N S\n"
  "innocent IH1 N AH0 S AH0 N T\n"
  "innovation IH2 N AH0 V EY1 SH AH0 N\n"
  "innovations IH2 N AH0 V EY1 SH AH0 N Z\n"
  "innovative IH1 N AH0 V EY2 T IH0 V\n"
  "inputs IH1 N P UH2 T S\n"
  "inquiries IH2 N K W AY1 ER0 IY0 Z\n"
  "inquisition IH2 N K W AH0 Z IH1 SH AH0 N\n"
  "inscribed IH2 N S K R AY1 B D\n"
  "insecure IH1 N S AH0 K Y ER0\n"
  "insecurities IH2 N S AH0 K Y UH1 R IH0 T IY0 Z\n"
  "insecurity IH2 N S IH0 K Y UH1 R IH0 T IY0\n"
  "insertion IH2 N S ER1 SH AH0 N\n"
  "insiders IH2 N S AY1 D ER0 Z\n"
  "insightful IH1 N S AY2 T F AH0 L\n"
  "insignificant IH2 N S IH0 G N Y IH1 F IH0 K AH0 N T\n"
  "insistence IH2 N S IH1 S T AH0 N S\n"
  "insomnia IH2 N S AA1 M N IY0 AH0\n"
  "inspiration IH2 N S P ER0 EY1 SH AH0 N\n"
  "inspirational IH2 N S P ER0 EY1 SH AH0 N AH0 L\n"
  "inspired IH2 N S P AY1 ER0 D\n"
  "instability IH2 N S T AH0 B IH1 L IH0 T IY0\n"
  "instagram IH2 N S T AH0 G R AE2 M\n"
  "installation IH2 N S T AH0 L EY1 SH AH0 N\n"
  "installations IH2 N S T AH0 L EY1 SH AH0 N Z\n"
  "installment IH2 N S T AO1 L M AH0 N T\n"
  "instance IH1 N S T AH0 N S\n"
  "instances IH1 N S T AH0 N S AH0 Z\n"
  "instant IH1 N S T AH0 N T\n"
  "instantly IH1 N S T AH0 N T L IY0\n"
  "instinct IH1 N S T IH0 NG K T\n"
  "instinctively IH2 N S T IH1 NG K T IH0 V L IY2\n"
  "instincts IH1 N S T IH0 NG K T S\n"
  "institute IH1 N S T AH0 T UW2 T\n"
  "instituted IH1 N S T AH0 T UW2 T IH0 D\n"
  "institutes IH1 N S T AH0 T UW2 T S\n"
  "instruction IH2 N S T R AH1 K SH AH0 N\n"
  "instrument IH1 N S T R AH0 M AH0 N T\n"
  "instrumental IH2 N S T R AH0 M EH1 N T AH0 L\n"
  "instrumentation IH2 N S T R AH0 M EH2 N T EY1 SH AH0 N\n"
  "instruments IH1 N S T R AH0 M AH0 N T S\n"
  "insufficient IH2 N S AH0 F IH1 SH AH0 N T\n"
  "insulated IH1 N S AH0 L EY2 T AH0 D\n"
  "insulation IH2 N S AH0 L EY1 SH AH0 N\n"
  "insulin IH1 N S AH0 L AH0 N\n"
  "insurance IH2 N SH UH1 R AH0 N S\n"
  "insure IH2 N SH UH1 R\n"
  "insured IH2 N SH UH1 R D\n"
  "insurer IH2 N SH UH1 R ER0\n"
  "insurers IH2 N SH UH1 R ER0 Z\n"
  "insurgency IH2 N S ER1 JH AH0 N S IY0\n"
  "insurgents IH2 N S ER1 JH AH0 N T S\n"
  "integer IH1 N T AH0 JH ER0\n"
  "integral IH1 N T AH0 G R AH0 L\n"
  "integrate IH1 N T AH0 G R EY2 T\n"
  "integrated IH1 N T AH0 G R EY2 T AH0 D\n"
  "integrating IH1 N T AH0 G R EY2 T IH0 NG\n"
  "integration IH2 N T AH0 G R EY1 SH AH0 N\n"
  "intellect IH1 N T AH0 L EH2 K T\n"
  "intellectual IH2 N T AH0 L EH1 K CH UW0 AH0 L\n"
  "intellectually IH2 N T AH0 L EH1 K CH UW0 AH0 L IY0\n"
  "intellectuals IH2 N T AH0 L EH1 K CH UW0 AH0 L Z\n"
  "intelligence IH2 N T EH1 L AH0 JH AH0 N S\n"
  "intelligent IH2 N T EH1 L AH0 JH AH0 N T\n"
  "intensified IH0 N T EH1 N S AH0 F AY2 D\n"
  "intention IH2 N T EH1 N CH AH0 N\n"
  "intentions IH2 N T EH1 N CH AH0 N Z\n"
  "interact IH2 N T ER0 AE1 K T\n"
  "interacting IH2 N T ER0 AE1 K T IH0 NG\n"
  "interaction IH2 N T ER0 AE1 K SH AH0 N\n"
  "interactions IH2 N T ER0 AE1 K SH AH0 N Z\n"
  "interactive IH2 N T ER0 AE1 K T IH0 V\n"
  "intercept IH2 N T ER0 S EH1 P T\n"
  "intercepted IH2 N T ER0 S EH1 P T AH0 D\n"
  "interception IH2 N T ER0 S EH1 P SH AH0 N\n"
  "interchange IH2 N T ER0 CH EY1 N JH\n"
  "interchangeable IH2 N T ER0 CH EY1 N JH AH0 B AH0 L\n"
  "interconnected IH2 N T ER0 K AH0 N EH1 K T IH0 D\n"
  "intercourse IH1 N T ER0 K AO2 R S\n"
  "interdisciplinary IH2 N T ER0 D IH1 S AH0 P L AH0 N EH2 R IY0\n"
  "interest IH1 N T R AH0 S T\n"
  "interested IH1 N T R AH0 S T IH0 D\n"
  "interesting IH1 N T R AH0 S T IH0 NG\n"
  "interestingly IH1 N T ER0 EH2 S T IH0 NG L IY0\n"
  "interests IH1 N T R AH0 S T S\n"
  "interface IH1 N T ER0 F EY2 S\n"
  "interfaces IH1 N T ER0 F EY2 S IH0 Z\n"
  "interfere IH2 N T ER0 F IH1 R\n"
  "interference IH2 N T ER0 F IH1 R AH0 N S\n"
  "interfering IH2 N T ER0 F IH1 R IH0 NG\n"
  "interim IH1 N T ER0 AH0 M\n"
  "interior IH2 N T IH1 R IY0 ER0\n"
  "interiors IH2 N T IH1 R IY0 ER0 Z\n"
  "intermediate IH2 N T ER0 M IY1 D IY0 IH0 T\n"
  "intermittent IH2 N T ER0 M IH1 T AH0 N T\n"
  "intern IH1 N T ER0 N\n"
  "international IH2 N T ER0 N AE1 SH AH0 N AH0 L\n"
  "internationally IH2 N T ER0 N AE1 SH AH0 N AH0 L IY0\n"
  "internet IH1 N T ER0 N EH2 T\n"
  "interns IH1 N T ER0 N Z\n"
  "internship IH1 N T ER0 N SH IH2 P\n"
  "internships IH1 N T ER0 N SH IH2 P S\n"
  "interpersonal IH2 N T ER0 P ER1 S AH0 N AH0 L\n"
  "interpret IH2 N T ER1 P R AH0 T\n"
  "interpretation IH2 N T ER2 P R IH0 T EY1 SH AH0 N\n"
  "interpretations IH2 N T ER2 P R IH0 T EY1 SH AH0 N Z\n"
  "interpreted IH2 N T ER1 P R AH0 T AH0 D\n"
  "interpreter IH2 N T ER1 P R AH0 T ER0\n"
  "interpreting IH1 N T ER0 P R EH2 T IH0 NG\n"
  "interracial IH2 N T ER0 R EY1 SH AH0 L\n"
  "interrogation IH2 N T EH2 R AH0 G EY1 SH AH0 N\n"
  "interrupt IH2 N T ER0 AH1 P T\n"
  "interrupted IH2 N T ER0 AH1 P T IH0 D\n"
  "interrupting IH2 N T ER0 AH1 P T IH0 NG\n"
  "interruption IH2 N T ER0 AH1 P SH AH0 N\n"
  "intersection IH2 N T ER0 S EH1 K SH AH0 N\n"
  "intersections IH2 N T ER0 S EH1 K SH AH0 N Z\n"
  "interstate IH2 N T ER0 S T EY1 T\n"
  "interstellar IH2 N T ER0 S T EH1 L ER0\n"
  "interval IH1 N T ER0 V AH0 L\n"
  "intervals IH1 N T ER0 V AH0 L Z\n"
  "intervene IH2 N T ER0 V IY1 N\n"
  "intervened IH2 N T ER0 V IY1 N D\n"
  "intervening IH2 N T ER0 V IY1 N IH0 NG\n"
  "intervention IH2 N T ER0 V EH1 N SH AH0 N\n"
  "interventions IH2 N T ER0 V EH1 N SH AH0 N Z\n"
  "interview IH1 N T ER0 V Y UW2\n"
  "interviewed IH1 N T ER0 V Y UW2 D\n"
  "interviewer IH1 N T ER0 V Y UW2 ER0\n"
  "interviewing IH1 N T ER0 V Y UW2 IH0 NG\n"
  "interviews IH1 N T ER0 V Y UW2 Z\n"
  "intestinal IH0 N T EH1 S T AH0 N AH0 L\n"
  "intimacy IH1 N T AH0 M AH0 S IY0\n"
  "intimate IH1 N T AH0 M AH0 T\n"
  "intolerance IH2 N T AA1 L ER0 AH0 N S\n"
  "intolerant IH2 N T AA1 L ER0 AH0 N T\n"
  "intra IH1 N T R AA0\n"
  "intricate IH1 N T R AH0 K AH0 T\n"
  "intrigue IH2 N T R IY1 G\n"
  "intrigued IH1 N T R IY0 G D\n"
  "intriguing IH2 N T R IY1 G IH0 NG\n"
  "introduce IH2 N T R AH0 D UW1 S\n"
  "introduced IH2 N T R AH0 D UW1 S T\n"
  "introduces IH2 N T R AH0 D UW1 S IH0 Z\n"
  "introducing IH2 N T R AH0 D UW1 S IH0 NG\n"
  "introduction IH2 N T R AH0 D AH1 K SH AH0 N\n"
  "introductions IH2 N T R AH0 D AH1 K SH AH0 N Z\n"
  "introductory IH2 N T R AH0 D AH1 K T ER0 IY0\n"
  "intrusive IH2 N T R UW1 S IH0 V\n"
  "intuitive IH2 N T UW1 AH0 T IH0 V\n"
  "invaders IH2 N V EY1 D ER0 Z\n"
  "invalid IH1 N V AH0 L AH0 D\n"
  "invaluable IH2 N V AE1 L Y AH0 B AH0 L\n"
  "invariably IH2 N V EH1 R IY0 AH0 B L IY0\n"
  "invasion IH2 N V EY1 ZH AH0 N\n"
  "inventory IH2 N V AH0 N T AO1 R IY0\n"
  "inverness IH1 N V ER0 N EH2 S\n"
  "inversion IH2 N V ER1 ZH AH0 N\n"
  "investigate IH2 N V EH1 S T AH0 G EY2 T\n"
  "investigated IH2 N V EH1 S T AH0 G EY2 T AH0 D\n"
  "investigates IH2 N V EH1 S T AH0 G EY2 T S\n"
  "investigating IH2 N V EH1 S T AH0 G EY2 T IH0 NG\n"
  "investigation IH2 N V EH2 S T AH0 G EY1 SH AH0 N\n"
  "investigations IH2 N V EH2 S T AH0 G EY1 SH AH0 N Z\n"
  "investigative IH2 N V EH1 S T AH0 G EY2 T IH0 V\n"
  "investigator IH2 N V EH1 S T AH0 G EY2 T ER0\n"
  "investigators IH2 N V EH1 S T AH0 G EY2 T ER0 Z\n"
  "investment IH2 N V EH1 S T M AH0 N T\n"
  "investments IH2 N V EH1 S T M AH0 N T S\n"
  "invincible IH2 N V IH1 N S AH0 B AH0 L\n"
  "invisible IH2 N V IH1 Z AH0 B AH0 L\n"
  "involuntary IH2 N V AA1 L AH0 N T EH2 R IY0\n"
  "involvement IH2 N V AA1 L V M AH0 N T\n"
  "inward IH1 N W ER0 D\n"
  "io AY1 OW0\n"
  "ion AY1 AH0 N\n"
  "ions AY1 AH0 N Z\n"
  "ios IY1 OW0 S\n"
  "iowa AY1 AH0 W AH0\n"
  "ipad AY1 P AE2 D\n"
  "iphone AY1 F OW2 N\n"
  "iphones AY1 F OW2 N Z\n"
  "ipod AY1 P AA2 D\n"
  "iq AY1 K Y UW1\n"
  "ira AY1 R AH0\n"
  "iranian IH2 R AA1 N IY0 AH0 N\n"
  "iraq IH2 R AA1 K\n"
  "iraqi IH2 R AE1 K IY0\n"
  "ireland AY1 ER0 L AH0 N D\n"
  "irene AY0 R IY1 N\n"
  "iron AY1 ER0 N\n"
  "ironic AY0 R AA1 N IH0 K\n"
  "ironically AY0 R AA1 N IH0 K L IY0\n"
  "irons AY1 ER0 N Z\n"
  "irrational IH2 R AE1 SH AH0 N AH0 L\n"
  "irregular IH2 R EH1 G Y AH0 L ER0\n"
  "irregularities IH2 R EH0 G Y AH0 L EH1 R AH0 T IY0 Z\n"
  "irrelevant IH2 R EH1 L AH0 V AH0 N T\n"
  "irresistible IH2 R IH0 Z IH1 S T AH0 B AH0 L\n"
  "irrespective IH2 R AH0 S P EH1 K T IH0 V\n"
  "irresponsible IH2 R AH0 S P AA1 N S AH0 B AH0 L\n"
  "irreversible IH2 R IH0 V ER1 S AH0 B AH0 L\n"
  "irrigation IH2 R AH0 G EY1 SH AH0 N\n"
  "irritated IH1 R AH0 T EY2 T AH0 D\n"
  "irritating IH1 R AH0 T EY2 T IH0 NG\n"
  "irritation IH2 R IH0 T EY1 SH AH0 N\n"
  "irs AY1 AA2 R EH1 S\n"
  "irvine ER1 V AY0 N\n"
  "isa IY1 S AH0\n"
  "isaac AY1 Z AH0 K\n"
  "isabel IH1 Z AH0 B EH2 L\n"
  "isabella IH2 Z AH0 B EH1 L AH0\n"
  "isabelle IH1 Z AH0 B EH2 L\n"
  "isaiah AY2 Z EY1 AH0\n"
  "isis AY1 S AH0 S\n"
  "islam IH2 S L AA1 M\n"
  "islamabad IH2 S L AE1 M AH0 B AE0 D\n"
  "islamic IH2 Z L AA1 M IH0 K\n"
  "islamist IH1 S L AH0 M IH0 S T\n"
  "island AY1 L AH0 N D\n"
  "islanders AY1 L AH0 N D ER0 Z\n"
  "islands AY1 L AH0 N D Z\n"
  "isle AY1 L\n"
  "isles AY1 L Z\n"
  "isolate AY1 S AH0 L EY2 T\n"
  "isolated AY1 S AH0 L EY2 T AH0 D\n"
  "isolation AY2 S AH0 L EY1 SH AH0 N\n"
  "israel IH1 Z R IY0 AH0 L\n"
  "israeli IH2 Z R EY1 L IY0\n"
  "israelis IH2 Z R EY1 L IY0 Z\n"
  "issuance IH1 SH UW0 AH0 N S\n"
  "issues IH1 SH UW0 Z\n"
  "istanbul IH2 S T AA0 N B UW1 L\n"
  "italia IY0 T AE1 L IY0 AH0\n"
  "italian IH2 T AE1 L Y AH0 N\n"
  "italians IH2 T AE1 L Y AH0 N Z\n"
  "italy IH1 T AH0 L IY0\n"
  "item AY1 T AH0 M\n"
  "items AY1 T AH0 M Z\n"
  "iteration IH2 T ER0 EY1 SH AH0 N\n"
  "itunes AY1 T UW2 N Z\n"
  "ivan AY1 V AH0 N\n"
  "ivory AY1 V ER0 IY0\n"
  "j JH EY1\n"
  "ja Y AA1\n"
  "jacket JH AE1 K AH0 T\n"
  "jackets JH AE1 K IH0 T S\n"
  "jacksonville JH AE1 K S AH0 N V IH2 L\n"
  "jacob JH EY1 K AH0 B\n"
  "jacobs JH EY1 K AH0 B Z\n"
  "jacqueline JH AE1 K W AH0 L IH0 N\n"
  "jacques ZH AA1 K\n"
  "jae JH EY1\n"
  "jaguar JH AE1 G W AA2 R\n"
  "jai JH AY1\n"
  "jaime HH AY1 M IY0\n"
  "jakarta JH AH0 K AA1 R T AH0\n"
  "jamaica JH AH0 M EY1 K AH0\n"
  "jamaican JH AH0 M EY1 K AH0 N\n"
  "jamal JH AH0 M AA1 L\n"
  "janeiro JH AH0 N EH1 R OW2\n"
  "janet JH AE1 N AH0 T\n"
  "january JH AE1 N Y UW0 EH2 R IY0\n"
  "japan JH AH0 P AE1 N\n"
  "japanese JH AE2 P AH0 N IY1 Z\n"
  "jared JH EH1 R IH0 D\n"
  "java JH AA1 V AH0\n"
  "javascript JH AA1 V AH0 S K R IH2 P T\n"
  "javier HH AA2 V IY0 EH1 R\n"
  "jay JH EY1\n"
  "jays JH EY1 Z\n"
  "jealous JH EH1 L AH0 S\n"
  "jealousy JH EH1 L AH0 S IY0\n"
  "jedi JH EH1 D IY2\n"
  "jellyfish JH EH1 L IY0 F IH2 SH\n"
  "jenna JH EH1 N AH0\n"
  "jennifer JH EH1 N AH0 F ER0\n"
  "jensen JH EH1 N S AH0 N\n"
  "jeopardy JH EH1 P ER0 D IY0\n"
  "jeremiah JH EH2 R AH0 M AY1 AH0\n"
  "jeremy JH EH1 R AH0 M IY2\n"
  "jericho JH EH1 R IH0 K OW2\n"
  "jerome JH ER0 OW1 M\n"
  "jerry JH EH1 R IY0\n"
  "jersey JH ER1 Z IY0\n"
  "jerseys JH ER1 Z IY0 Z\n"
  "jerusalem JH ER0 UW1 S AH0 L AH0 M\n"
  "jesse JH EH1 S IY0\n"
  "jessica JH EH1 S IH0 K AH0\n"
  "jesus JH IY1 Z AH0 S\n"
  "jewel JH UW1 AH0 L\n"
  "jewelry JH UW1 AH0 L R IY0\n"
  "jewels JH UW1 AH0 L Z\n"
  "jfk JH IY1 EH2 F K EY1\n"
  "ji JH IY1\n"
  "jihad JH IY1 HH AE0 D\n"
  "jimi JH IH1 M IY0\n"
  "joanna JH OW0 AE1 N AH0\n"
  "joanne JH OW2 AE1 N\n"
  "joaquin W AA2 K IY1 N\n"
  "joel JH OW1 AH0 L\n"
  "johan Y OW0 HH AA1 N\n"
  "johann Y OW1 HH AA0 N\n"
  "johannesburg JH OW2 HH AE1 N IH0 S B ER0 G\n"
  "jon JH AA1 N\n"
  "jonah JH OW1 N AH0\n"
  "jonas JH OW1 N AH0 S\n"
  "jonathan JH AA1 N AH0 TH AH0 N\n"
  "jordan JH AO1 R D AH0 N\n"
  "jorge HH AO1 R HH EY0\n"
  "jose HH OW2 Z EY1\n"
  "joseph JH OW1 S AH0 F\n"
  "josephine JH OW1 S AH0 F IY2 N\n"
  "joshua JH AA1 SH UW2 AH0\n"
  "journal JH ER1 N AH0 L\n"
  "journalism JH ER1 N AH0 L IH2 Z AH0 M\n"
  "journalist JH ER1 N AH0 L AH0 S T\n"
  "journalistic JH ER2 N AH0 L IH1 S T IH0 K\n"
  "journalists JH ER1 N AH0 L AH0 S T S\n"
  "journals JH ER1 N AH0 L Z\n"
  "journey JH ER1 N IY0\n"
  "journeys JH ER1 N IY0 Z\n"
  "joyful JH OY1 F AH0 L\n"
  "joys JH OY1 Z\n"
  "jr JH UW1 N Y ER0\n"
  "juan W AA1 N\n"
  "jubilee JH UW1 B AH0 L IY2\n"
  "judah JH UW1 D AH0\n"
  "judaism JH UW1 D EY0 IH2 Z AH0 M\n"
  "judas JH UW1 D AH0 S\n"
  "judgement JH AH1 JH M AH0 N T\n"
  "judgment JH AH1 JH M AH0 N T\n"
  "judgments JH AH1 JH M AH0 N T S\n"
  "judiciary JH UW0 D IH1 SH IY0 EH2 R IY0\n"
  "judy JH UW1 D IY0\n"
  "juice JH UW1 S\n"
  "juices JH UW1 S AH0 Z\n"
  "juicy JH UW1 S IY0\n"
  "julia JH UW1 L Y AH0\n"
  "julian JH UW1 L IY0 AH0 N\n"
  "julien JH UW1 L IY0 AH0 N\n"
  "juliet JH UW1 L IY0 EH2 T\n"
  "juliett JH UW1 L IY0 EH2 T\n"
  "julio JH UW1 L IY0 OW0\n"
  "julius JH UW1 L Y AH0 S\n"
  "july JH UW2 L AY1\n"
  "junction JH AH1 NG K SH AH0 N\n"
  "jung Y UH1 NG\n"
  "junior JH UW1 N Y ER0\n"
  "juniors JH UW1 N Y ER0 Z\n"
  "junta HH UH1 N T AH0\n"
  "jupiter JH UW1 P AH0 T ER0\n"
  "jury JH UH1 R IY0\n"
  "justification JH AH2 S T AH0 F AH0 K EY1 SH AH0 N\n"
  "justified JH AH1 S T AH0 F AY2 D\n"
  "justify JH AH1 S T AH0 F AY2\n"
  "justifying JH AH1 S T AH0 F AY2 IH0 NG\n"
  "juvenile JH UW1 V AH0 N AH0 L\n"
  "k K EY1\n"
  "ka K AA1\n"
  "kabul K AA1 B UH0 L\n"
  "kahn K AA1 N\n"
  "kai K AY1\n"
  "kaiser K AY1 Z ER0\n"
  "kangaroo K AE2 NG G ER0 UW1\n"
  "kansas K AE1 N Z AH0 S\n"
  "kaplan K AE1 P L AH0 N\n"
  "kapoor K AH0 P UW1 R\n"
  "kappa K AE1 P AH0\n"
  "kara K EH1 R AH0\n"
  "karachi K AA0 R AA1 CH IY0\n"
  "karaoke K EH2 R IY0 OW1 K IY0\n"
  "karate K ER0 AA1 T IY0\n"
  "kardashian K AA1 D AH0 SH EY2 N\n"
  "karen K EH1 R AH0 N\n"
  "karma K AA1 R M AH0\n"
  "kashmir K AE1 SH M IH0 R\n"
  "katherine K AE1 TH ER0 IH0 N\n"
  "katrina K AH0 T R IY1 N AH0\n"
  "katz K AE1 T S\n"
  "kaufman K AO1 F M AH0 N\n"
  "kay K EY1\n"
  "kazakhstan K AA2 Z AA0 K S T AA1 N\n"
  "ke K EH1\n"
  "kendall K EH1 N D AH0 L\n"
  "kennedy K EH1 N AH0 D IY0\n"
  "kenneth K EH1 N IH0 TH\n"
  "kensington K EH1 N Z IH0 NG T AH0 N\n"
  "kentucky K AH0 N T AH1 K IY0\n"
  "kenya K EH1 N Y AH0\n"
  "kenyan K EH1 N Y AH0 N\n"
  "kerala K EH2 R AA1 L AH0\n"
  "kernel K ER1 N AH0 L\n"
  "kerry K EH1 R IY0\n"
  "keyboard K IY1 B AO2 R D\n"
  "keyboards K IY1 B AO2 R D Z\n"
  "keynes K EY1 N Z\n"
  "keys K IY1 Z\n"
  "keyword K IY1 W ER2 D\n"
  "keywords K IY1 W ER2 D Z\n"
  "kgb K EY2 JH IY2 B IY1\n"
  "khalid K AA1 L IH0 D\n"
  "khalifa K AH0 L IY1 F AH0\n"
  "khan K AA1 N\n"
  "ki K IY1\n"
  "kia K IY1 ER0\n"
  "kidneys K IH1 D N IY0 Z\n"
  "kiev K IY2 EH1 V\n"
  "kilo K IY1 L OW2\n"
  "kilohertz K IH1 L AH0 HH ER2 T S\n"
  "kilometers K AH0 L AA1 M AH2 T ER0 Z\n"
  "kilometres K IH2 L AO1 M AH2 T ER0 Z\n"
  "kilos K IY1 L OW2 Z\n"
  "kinase K AY1 N EY2 Z\n"
  "kinda K IH1 N D AH0\n"
  "kindergarten K IH1 N D ER0 G AA2 R T AH0 N\n"
  "kindle K IH1 N D AH0 L\n"
  "kindness K AY1 N D N AH0 S\n"
  "kirsten K ER1 S T AH0 N\n"
  "kitchen K IH1 CH AH0 N\n"
  "kitchens K IH1 CH AH0 N Z\n"
  "kitten K IH1 T AH0 N\n"
  "kittens K IH1 T AH0 N Z\n"
  "kiwi K IY1 W IY0\n"
  "klaus K L AW1 S\n"
  "klein K L AY1 N\n"
  "knowledge N AA1 L AH0 JH\n"
  "knowledgeable N AA1 L AH0 JH AH0 B AH0 L\n"
  "kobe K OW1 B EY0\n"
  "koch K AO1 CH\n"
  "kodak K OW1 D AE2 K\n"
  "korean K AO2 R IY1 AH0 N\n"
  "koreans K AO2 R IY1 AH0 N Z\n"
  "kosher K OW1 SH ER0\n"
  "kosovo K OW1 S OW0 V OW2\n"
  "kris K R IH1 S\n"
  "krishna K R IH1 SH N AH0\n"
  "kristen K R IH1 S T AH0 N\n"
  "ku K UW1\n"
  "kuala K W AA1 L AH0\n"
  "kudos K UW1 D OW0 S\n"
  "kumar K UW0 M AA1 R\n"
  "kuwait K UW0 W EY1 T\n"
  "kyle K AY1 L\n"
  "kylie K AY1 L IY2\n"
  "kyoto K Y OW1 T OW0\n"
  "l EH1 L\n"
  "la L AA1\n"
  "label L EY1 B AH0 L\n"
  "labeled L EY1 B AH0 L D\n"
  "labeling L EY1 B AH0 L IH0 NG\n"
  "labelled L EY1 B AH0 L D\n"
  "labels L EY1 B AH0 L Z\n"
  "labor L EY1 B ER0\n"
  "laboratories L AE1 B R AH0 T AO2 R IY0 Z\n"
  "laboratory L AE1 B R AH0 T AO2 R IY0\n"
  "laborers L EY1 B ER0 ER0 Z\n"
  "labour L EY1 B ER0\n"
  "labrador L AE1 B R AH0 D AO2 R\n"
  "labyrinth L AE1 B ER0 IH2 N TH\n"
  "lacey L EY1 S IY0\n"
  "lacrosse L AH0 K R AO1 S\n"
  "laden L EY1 D AH0 N\n"
  "ladies L EY1 D IY0 Z\n"
  "lafayette L AA2 F IY0 EH1 T\n"
  "lagoon L AH0 G UW1 N\n"
  "lagos L EY1 G AO0 S\n"
  "lahore L AA0 HH AO1 R\n"
  "lai L AY1\n"
  "lakers L EY1 K ER0 Z\n"
  "lama L AA1 M AH0\n"
  "lamar L AH0 M AA1 R\n"
  "lamb L AE1 M\n"
  "lament L AH0 M EH1 N T\n"
  "lana L AE1 N AH0\n"
  "lancashire L AE1 NG K AH0 SH AY2 R\n"
  "lanka L AE1 NG K AH0\n"
  "lankan L AE1 NG K AH0 N\n"
  "lao L AW1\n"
  "laos L AA1 OW0 S\n"
  "lara L AA1 R AH0\n"
  "largest L AA1 R JH AH0 S T\n"
  "larry L EH1 R IY0\n"
  "larvae L AA1 R V IY0\n"
  "las L AA1 S\n"
  "laser L EY1 Z ER0\n"
  "lasers L EY1 Z ER0 Z\n"
  "latency L EY1 T AH0 N S IY0\n"
  "latent L EY1 T AH0 N T\n"
  "latest L EY1 T AH0 S T\n"
  "latex L EY1 T EH2 K S\n"
  "latin L AE1 T AH0 N\n"
  "latina L AA0 T IY1 N AH0\n"
  "latino L AA0 T IY1 N OW0\n"
  "latinos L AA0 T IY1 N OW0 S\n"
  "latitude L AE1 T AH0 T UW2 D\n"
  "latte L AA1 T EY2\n"
  "lattice L AE1 T AH0 S\n"
  "latvia L AE1 T V IY0 AH0\n"
  "lau L AW1\n"
  "laugh L AE1 F\n"
  "laughed L AE1 F T\n"
  "laughing L AE1 F IH0 NG\n"
  "laughs L AE1 F S\n"
  "laughter L AE1 F T ER0\n"
  "laundering L AO1 N D ER0 IH0 NG\n"
  "laura L AO1 R AH0\n"
  "laurel L AO1 R AH0 L\n"
  "lauren L AO1 R AH0 N\n"
  "laurence L AO1 R AH0 N S\n"
  "laurent L AO1 R AH0 N T\n"
  "lava L AA1 V AH0\n"
  "lavender L AE1 V AH0 N D ER0\n"
  "lawful L AO1 F AH0 L\n"
  "lawless L AO1 L AH0 S\n"
  "lawmakers L AO1 M EY2 K ER0 Z\n"
  "lawrence L AO1 R AH0 N S\n"
  "lawsuit L AO1 S UW2 T\n"
  "lawsuits L AO1 S UW2 T S\n"
  "lawyer L AO1 Y ER0\n"
  "lawyers L AO1 Y ER0 Z\n"
  "layered L EY1 ER0 D\n"
  "lays L EY1 Z\n"
  "lazarus L AE1 Z ER0 AH0 S\n"
  "lb P AW1 N D\n"
  "lbs P AW1 N D Z\n"
  "le L AH0\n"
  "leaflets L IY1 F L AH0 T S\n"
  "leagues L IY1 G Z\n"
  "leah L IY1 AH0\n"
  "lease L IY1 S\n"
  "leased L IY1 S T\n"
  "leases L IY1 S IH0 Z\n"
  "leasing L IY1 S IH0 NG\n"
  "leather L EH1 DH ER0\n"
  "lebanese L EH1 B AH0 N IY2 Z\n"
  "lebanon L EH1 B AH0 N AH0 N\n"
  "leftover L EH1 F T OW2 V ER0\n"
  "leftovers L EH1 F T OW2 V ER0 Z\n"
  "legacy L EH1 G AH0 S IY0\n"
  "legal L IY1 G AH0 L\n"
  "legality L IY0 G AE1 L AH0 T IY0\n"
  "legalization L IY2 G AH0 L AH0 Z EY1 SH AH0 N\n"
  "legalize L IY1 G AH0 L AY2 Z\n"
  "legalized L IY1 G AH0 L AY2 Z D\n"
  "legally L IY1 G AH0 L IY0\n"
  "legend L EH1 JH AH0 N D\n"
  "legendary L EH1 JH AH0 N D EH2 R IY0\n"
  "legends L EH1 JH AH0 N D Z\n"
  "legion L IY1 JH AH0 N\n"
  "legions L IY1 JH AH0 N Z\n"
  "legislation L EH2 JH AH0 S L EY1 SH AH0 N\n"
  "legislative L EH1 JH AH0 S L EY2 T IH0 V\n"
  "legislators L EH1 JH AH0 S L EY2 T ER0 Z\n"
  "legislature L EH1 JH AH0 S L EY2 CH ER0\n"
  "legislatures L EH1 JH IH0 S L EY2 CH ER0 Z\n"
  "legitimacy L AH0 JH IH1 T AH0 M AH0 S IY0\n"
  "legitimate L AH0 JH IH1 T AH0 M AH0 T\n"
  "legitimately L AH0 JH IH1 T AH0 M AH0 T L IY0\n"
  "lehman L IY1 M AH0 N\n"
  "leicester L EH1 S T ER0\n"
  "leigh L IY1\n"
  "leipzig L AY1 P S IH0 G\n"
  "lena L IY1 N AH0\n"
  "lenses L EH1 N Z AH0 Z\n"
  "leon L IY1 AA0 N\n"
  "leonard L EH1 N ER0 D\n"
  "leonardo L IY2 AH0 N AA1 R D OW0\n"
  "leopard L EH1 P ER0 D\n"
  "leroy L IY1 R OY2\n"
  "les L EH1 S\n"
  "lesbian L EH1 Z B IY0 AH0 N\n"
  "lesbians L EH1 Z B IY0 AH0 N Z\n"
  "lesions L IY1 ZH AH0 N Z\n"
  "lessen L EH1 S AH0 N\n"
  "lessons L EH1 S AH0 N Z\n"
  "lethal L IY1 TH AH0 L\n"
  "lettuce L EH1 T AH0 S\n"
  "leukemia L UW0 K IY1 M IY0 AH0\n"
  "level L EH1 V AH0 L\n"
  "leveled L EH1 V AH0 L D\n"
  "levels L EH1 V AH0 L Z\n"
  "levi L IY1 V AY0\n"
  "levine L AH0 V IY1 N\n"
  "li L IY1\n"
  "liabilities L AY2 AH0 B IH1 L AH0 T IY0 Z\n"
  "liability L AY2 AH0 B IH1 L IH0 T IY0\n"
  "liable L AY1 AH0 B AH0 L\n"
  "liaison L IY0 EY1 Z AA2 N\n"
  "liam L IY1 AH0 M\n"
  "liar L AY1 ER0\n"
  "liars L AY1 ER0 Z\n"
  "libel L AY1 B AH0 L\n"
  "liberal L IH1 B ER2 AH0 L\n"
  "liberalism L IH1 B ER2 AH0 L IH2 Z AH0 M\n"
  "liberals L IH1 B ER2 AH0 L Z\n"
  "liberated L IH1 B ER2 EY2 T IH0 D\n"
  "liberia L AY2 B IH1 R IY2 AH0\n"
  "libertarian L IH2 B ER2 T EH1 R IY2 AH0 N\n"
  "liberties L IH1 B ER0 T IY2 Z\n"
  "liberty L IH1 B ER0 T IY2\n"
  "librarian L AY0 B R EH1 R IY2 AH0 N\n"
  "librarians L AY0 B R EH1 R IY2 AH0 N Z\n"
  "libraries L AY1 B R EH0 R IY2 Z\n"
  "library L AY1 B R EH0 R IY2\n"
  "libya L IH1 B IY2 AH0\n"
  "libyan L IH1 B IY2 AH0 N\n"
  "licence L AY1 S AH0 N S\n"
  "licences L AY1 S AH0 N S IH0 Z\n"
  "license L AY1 S AH0 N S\n"
  "licensed L AY1 S AH0 N S T\n"
  "licenses L AY1 S AH0 N S IH0 Z\n"
  "licensing L AY1 S AH0 N S IH0 NG\n"
  "lieu L UW1\n"
  "lieutenant L UW0 T EH1 N AH0 N T\n"
  "lifelong L AY1 F L AO1 NG\n"
  "lifespan L AY1 F S P AE2 N\n"
  "lifestyle L AY1 F S T AY2 L\n"
  "lifestyles L AY1 F S T AY2 L Z\n"
  "lifetime L AY1 F T AY2 M\n"
  "ligament L IH1 G AH0 M AH0 N T\n"
  "lighten L AY1 T AH0 N\n"
  "lighthouse L AY1 T HH AW2 S\n"
  "likelihood L AY1 K L IY0 HH UH2 D\n"
  "likeness L AY1 K N AH0 S\n"
  "likewise L AY1 K W AY2 Z\n"
  "lillian L IH1 L IY0 AH0 N\n"
  "lily L IH1 L IY0\n"
  "lima L IY1 M AH0\n"
  "limb L IH1 M\n"
  "limbs L IH1 M Z\n"
  "limestone L AY1 M S T OW2 N\n"
  "limit L IH1 M AH0 T\n"
  "limiting L IH1 M AH0 T IH0 NG\n"
  "limitless L IH1 M AH0 T L AH0 S\n"
  "limits L IH1 M AH0 T S\n"
  "lincoln L IH1 NG K AH0 N\n"
  "lincolnshire L IH1 NG K AH0 N SH IH2 R\n"
  "linda L IH1 N D AH0\n"
  "lindsay L IH1 N D Z IY0\n"
  "lindsey L IH1 N D Z IY0\n"
  "lineage L IH1 N IY0 AH0 JH\n"
  "linear L IH1 N IY0 ER0\n"
  "linebacker L AY1 N B AE2 K ER0\n"
  "linen L IH1 N AH0 N\n"
  "lineup L AY1 N AH2 P\n"
  "lingerie L AA1 N ZH ER0 EY2\n"
  "lingering L IH1 NG G ER0 IH0 NG\n"
  "linkedin L IH1 NG K T IH2 N\n"
  "lion L AY1 AH0 N\n"
  "lionel L AY1 AH0 N AH0 L\n"
  "lions L AY1 AH0 N Z\n"
  "lipid L AY1 P AH0 D\n"
  "liquidity L IH0 K W IH1 D AH0 T IY0\n"
  "liquor L IH1 K ER0\n"
  "lisa L IY1 S AH0\n"
  "lisbon L IH1 Z B AH0 N\n"
  "listen L IH1 S AH0 N\n"
  "listened L IH1 S AH0 N D\n"
  "listener L IH1 S AH0 N ER0\n"
  "listeners L IH1 S AH0 N ER0 Z\n"
  "listening L IH1 S AH0 N IH0 NG\n"
  "listens L IH1 S AH0 N Z\n"
  "liter L IY1 T ER0\n"
  "literacy L IH1 T ER0 AH0 S IY0\n"
  "literary L IH1 T ER0 EH2 R IY0\n"
  "literate L IH1 T ER0 AH0 T\n"
  "literature L IH1 T ER0 AH0 CH ER0\n"
  "lithium L IH1 TH IY0 AH0 M\n"
  "lithuania L IH2 TH AH0 W EY1 N IY0 AH0\n"
  "litigation L IH2 T AH0 G EY1 SH AH0 N\n"
  "liu L Y UW1\n"
  "livelihood L AY1 V L IY0 HH UH2 D\n"
  "liver L IH1 V ER0\n"
  "livestock L AY1 V S T AA2 K\n"
  "living L IH1 V IH0 NG\n"
  "liza L IY1 Z AH0\n"
  "lizard L IH1 Z ER0 D\n"
  "llc EH2 L EH2 L S IY2\n"
  "ln L EY1 N\n"
  "localities L OW0 K AE1 L IH0 T IY0 Z\n"
  "locality L OW0 K AE1 L AH0 T IY0\n"
  "localization L OW2 K AH0 L AH0 Z EY1 SH AH0 N\n"
  "localized L OW1 K AH0 L AY2 Z D\n"
  "located L OW1 K EY2 T AH0 D\n"
  "loch L AA1 K\n"
  "lockdown L AA1 K D AW2 N\n"
  "locomotive L OW2 K AH0 M OW1 T IH0 V\n"
  "locomotives L OW2 K AH0 M OW1 T IH0 V Z\n"
  "log L AO1 G\n"
  "logan L OW1 G AH0 N\n"
  "logged L AO1 G D\n"
  "logging L AO1 G IH0 NG\n"
  "logically L AA1 JH IH0 K L IY0\n"
  "login L AO1 G IH2 N\n"
  "logistics L AH0 JH IH1 S T IH0 K S\n"
  "logo L OW1 G OW0\n"
  "logos L OW1 G OW2 Z\n"
  "logs L AO1 G Z\n"
  "lois L OW1 AH0 S\n"
  "lol L AO1 L\n"
  "lola L OW1 L AH0\n"
  "loneliness L OW1 N L IY0 N AH0 S\n"
  "longest L AO1 NG G AH0 S T\n"
  "longevity L AO0 N JH EH1 V AH0 T IY0\n"
  "longing L AO1 NG IH0 NG\n"
  "longitude L AA1 N JH AH0 T UW2 D\n"
  "longitudinal L AA2 N JH AH0 T UW1 D AH0 N AH0 L\n"
  "longtime L AO1 NG T AY2 M\n"
  "loose L UW1 S\n"
  "loosely L UW1 S L IY0\n"
  "loosen L UW1 S AH0 N\n"
  "lopez L OW1 P EH0 Z\n"
  "lorenzo L ER0 EH1 N Z OW0\n"
  "loretta L ER0 EH1 T AH0\n"
  "lori L AO1 R IY0\n"
  "lorraine L ER0 EY1 N\n"
  "los L OW1 S\n"
  "lose L UW1 Z\n"
  "loser L UW1 Z ER0\n"
  "losers L UW1 Z ER0 Z\n"
  "loses L UW1 Z AH0 Z\n"
  "losing L UW1 Z IH0 NG\n"
  "losses L AO1 S AH0 Z\n"
  "lost L AO1 S T\n"
  "lotus L OW1 T AH0 S\n"
  "lou L UW1\n"
  "loudly L AW1 D L IY0\n"
  "louie L UW0 IY1\n"
  "louis L UW1 IH0 S\n"
  "louisa L UW0 IY1 Z AH0\n"
  "louise L UW0 IY1 Z\n"
  "louisiana L UW0 IY2 Z IY0 AE1 N AH0\n"
  "louisville L UW1 IY0 V IH2 L\n"
  "lounge L AW1 N JH\n"
  "lousy L AW1 Z IY0\n"
  "low L OW1\n"
  "lowell L OW1 AH0 L\n"
  "lowered L OW1 ER0 D\n"
  "lowering L OW1 ER0 IH0 NG\n"
  "lowest L OW1 AH0 S T\n"
  "lowry L AW1 R IY0\n"
  "loyalty L OY1 AH0 L T IY0\n"
  "lp EH1 L P IY1\n"
  "ls EH1 L EH1 S\n"
  "lsd EH2 L EH2 S D IY1\n"
  "ltd L IH1 M IH0 T IH0 D\n"
  "luc L UW1 K\n"
  "luca L UW1 K AH0\n"
  "lucas L UW1 K AH0 S\n"
  "lucia L UW1 SH AH0\n"
  "lucid L UW1 S AH0 D\n"
  "lucifer L UW1 S AH0 F ER0\n"
  "luckily L AH1 K AH0 L IY0\n"
  "lucrative L UW1 K R AH0 T IH0 V\n"
  "lucy L UW1 S IY0\n"
  "ludicrous L UW1 D AH0 K R AH0 S\n"
  "luigi L UW0 IY1 JH IY0\n"
  "luis L UW0 IY1 S\n"
  "luiz L UW1 Z\n"
  "lumpur L AH2 M P UH1 R\n"
  "luna L UW1 N AH0\n"
  "lunatic L UW1 N AH0 T IH2 K\n"
  "luncheon L AH1 N CH AH0 N\n"
  "lunchtime L AH1 N CH T AY2 M\n"
  "luther L UW1 TH ER0\n"
  "lutheran L UW1 TH ER0 AH0 N\n"
  "luxembourg L AH1 K S AH0 M B AO2 R G\n"
  "luxurious L AH0 G ZH ER1 IY0 AH0 S\n"
  "luxury L AH1 G ZH ER0 IY0\n"
  "lydia L IH1 D IY0 AH0\n"
  "lyle L AY1 L\n"
  "lymphoma L IH0 M F OW1 M AH0\n"
  "lyric L IH1 R IH0 K\n"
  "lyrics L IH1 R IH0 K S\n"
  "m EH1 M\n"
  "ma M AA1\n"
  "mabel M EY1 B AH0 L\n"
  "macau M AH0 K AW1\n"
  "macbeth M AH0 K B EH1 TH\n"
  "macdonald M AH0 K D AA1 N AH0 L D\n"
  "macedonia M AE2 S AH0 D OW1 N IY0 AH0\n"
  "mach M AA1 K\n"
  "machine M AH0 SH IY1 N\n"
  "machinery M AH0 SH IY1 N ER0 IY0\n"
  "machines M AH0 SH IY1 N Z\n"
  "macho M AA1 CH OW0\n"
  "mackay M AH0 K EY1\n"
  "mackenzie M AH0 K EH1 N Z IY0\n"
  "macmillan M AH0 K M IH1 L AH0 N\n"
  "madagascar M AE2 D AH0 G AE1 S K ER0\n"
  "madam M AE1 D AH0 M\n"
  "madame M AE1 D AH0 M\n"
  "madden M AE1 D AH0 N\n"
  "madeleine M AE2 D AH0 L EH1 N\n"
  "madison M AE1 D AH0 S AH0 N\n"
  "madness M AE1 D N AH0 S\n"
  "madonna M AH0 D AA1 N AH0\n"
  "madras M AE1 D R AH0 S\n"
  "madrid M AH0 D R IH1 D\n"
  "mae M EY1\n"
  "maestro M AY1 S T R OW0\n"
  "mafia M AA1 F IY0 AH0\n"
  "magazine M AE1 G AH0 Z IY2 N\n"
  "magazines M AE1 G AH0 Z IY2 N Z\n"
  "magician M AH0 JH IH1 SH AH0 N\n"
  "magna M AE1 G N AH0\n"
  "magnesium M AE0 G N IY1 Z IY0 AH0 M\n"
  "magnet M AE1 G N AH0 T\n"
  "magnets M AE1 G N AH0 T S\n"
  "magnificent M AE0 G N IH1 F AH0 S AH0 N T\n"
  "magnitude M AE1 G N AH0 T UW2 D\n"
  "maguire M AH0 G W AY1 R\n"
  "maharashtra M AA2 HH ER0 AA1 SH T R AH2\n"
  "maher M AA1 R\n"
  "mahogany M AH0 HH AA1 G AH0 N IY0\n"
  "mai M AY1\n"
  "maiden M EY1 D AH0 N\n"
  "maintenance M EY1 N T AH0 N AH0 N S\n"
  "majestic M AH0 JH EH1 S T IH0 K\n"
  "majesty M AE1 JH AH0 S T IY0\n"
  "major M EY1 JH ER0\n"
  "majority M AH0 JH AO1 R AH0 T IY0\n"
  "majors M EY1 JH ER0 Z\n"
  "makeover M AE1 K OW2 V ER0\n"
  "makers M EY1 K ER0 Z\n"
  "makeup M EY1 K AH2 P\n"
  "malaria M AH0 L EH1 R IY0 AH0\n"
  "malawi M AH0 L AA1 W IY0\n"
  "malay M EY1 L EY0\n"
  "malaysia M AH0 L EY1 ZH AH0\n"
  "malaysian M AH0 L EY1 ZH AH0 N\n"
  "malcolm M AE1 L K AH0 M\n"
  "maldives M AO1 L D AY2 V Z\n"
  "malfunction M AE0 L F AH1 NG K SH AH0 N\n"
  "mali M AA1 L IY0\n"
  "malibu M AE1 L AH0 B UW0\n"
  "malicious M AH0 L IH1 SH AH0 S\n"
  "malignant M AH0 L IH1 G N AH0 N T\n"
  "malone M AH0 L OW1 N\n"
  "malpractice M AE0 L P R AE1 K T AH0 S\n"
  "malta M AO1 L T AH0\n"
  "malware M AE1 L W EH2 R\n"
  "mama M AA1 M AH0\n"
  "mamma M AA1 M AH0\n"
  "mammoth M AE1 M AH0 TH\n"
  "mana M AA1 N AH0\n"
  "manageable M AE1 N IH0 JH AH0 B AH0 L\n"
  "management M AE1 N AH0 JH M AH0 N T\n"
  "managerial M AE2 N IH0 JH IH1 R IY0 AH0 L\n"
  "managing M AE1 N AH0 JH IH0 NG\n"
  "mandarin M AE1 N D ER0 AH0 N\n"
  "mandatory M AE1 N D AH0 T AO2 R IY0\n"
  "mandela M AE2 N D EH1 L AH0\n"
  "maneuver M AH0 N UW1 V ER0\n"
  "maneuvers M AH0 N UW1 V ER0 Z\n"
  "manga M AE1 NG G AH0\n"
  "manhattan M AE0 N HH AE1 T AH0 N\n"
  "mania M EY1 N IY0 AH0\n"
  "manifest M AE1 N AH0 F EH2 S T\n"
  "manifestation M AE2 N AH0 F EH0 S T EY1 SH AH0 N\n"
  "manifested M AE1 N AH0 F EH2 S T AH0 D\n"
  "manifesto M AE2 N AH0 F EH1 S T OW2\n"
  "manila M AH0 N IH1 L AH0\n"
  "manipulate M AH0 N IH1 P Y AH0 L EY2 T\n"
  "manipulated M AH0 N IH1 P Y AH0 L EY2 T IH0 D\n"
  "manipulating M AH0 N IH1 P Y AH0 L EY2 T IH0 NG\n"
  "manipulation M AH0 N IH2 P Y AH0 L EY1 SH AH0 N\n"
  "manipulative M AH0 N IH1 P Y AH0 L EY2 T IH0 V\n"
  "manitoba M AE2 N IH0 T OW1 B AH0\n"
  "mankind M AE1 N K AY1 N D\n"
  "mansfield M AE1 N Z F IY2 L D\n"
  "mantra M AE1 N T R AH0\n"
  "manu M AA1 N UW2\n"
  "manuel M AA0 N W EH1 L\n"
  "manufacture M AE2 N Y AH0 F AE1 K CH ER0\n"
  "manufactured M AE2 N Y AH0 F AE1 K CH ER0 D\n"
  "manufacturer M AE2 N Y AH0 F AE1 K CH ER0 ER0\n"
  "manufacturers M AE2 N Y AH0 F AE1 K CH ER0 ER0 Z\n"
  "manufactures M AE2 N Y AH0 F AE1 K CH ER0 Z\n"
  "manufacturing M AE2 N Y AH0 F AE1 K CH ER0 IH0 NG\n"
  "manuscript M AE1 N Y AH0 S K R IH2 P T\n"
  "manuscripts M AE1 N Y AH0 S K R IH2 P T S\n"
  "mao M AW1\n"
  "maple M EY1 P AH0 L\n"
  "mara M AA1 R AH0\n"
  "marathon M EH1 R AH0 TH AA2 N\n"
  "marcos M AA1 R K OW0 S\n"
  "margaret M AA1 R G ER0 IH0 T\n"
  "margarita M AA2 R G ER0 IY1 T AH0\n"
  "margin M AA1 R JH AH0 N\n"
  "marginal M AA1 R JH AH0 N AH0 L\n"
  "marginalized M AA1 R JH AH0 N AH0 L AY2 Z D\n"
  "marginally M AA1 R JH AH0 N AH0 L IY0\n"
  "margins M AA1 R JH AH0 N Z\n"
  "margot M AA1 R G OW0\n"
  "maria M ER0 IY1 AH0\n"
  "marian M EH1 R IY0 AH0 N\n"
  "marianne M EH2 R IY0 AE1 N\n"
  "marie M ER0 IY1\n"
  "marijuana M EH2 R AH0 W AA1 N AH0\n"
  "marilyn M EH1 R AH0 L AH0 N\n"
  "marina M ER0 IY1 N AH0\n"
  "marine M ER0 IY1 N\n"
  "mariners M EH1 R AH0 N ER0 Z\n"
  "marines M ER0 IY1 N Z\n"
  "mario M AA1 R IY0 OW0\n"
  "marion M EH1 R IY0 AH0 N\n"
  "marital M EH1 R AH0 T AH0 L\n"
  "maritime M EH1 R AH0 T AY2 M\n"
  "marjorie M AA1 R JH ER0 IY0\n"
  "markedly M AA1 R K AH0 D L IY0\n"
  "market M AA1 R K AH0 T\n"
  "marketed M AA1 R K AH0 T AH0 D\n"
  "marketers M AA2 R K AH0 T ER0 Z\n"
  "marketing M AA1 R K AH0 T IH0 NG\n"
  "marketplace M AA1 R K AH0 T P L EY2 S\n"
  "markets M AA1 R K AH0 T S\n"
  "maroon M ER0 UW1 N\n"
  "marquis M AA2 R K IY1\n"
  "marriage M EH1 R IH0 JH\n"
  "marriages M EH1 R IH0 JH IH0 Z\n"
  "married M EH1 R IY0 D\n"
  "marries M EH1 R IY0 Z\n"
  "marriott M EH1 R IY0 AH0 T\n"
  "marrow M EH1 R OW0\n"
  "marry M EH1 R IY0\n"
  "marrying M EH1 R IY0 IH0 NG\n"
  "marshall M AA1 R SH AH0 L\n"
  "marta M AA1 R T AH0\n"
  "martha M AA1 R TH AH0\n"
  "martian M AA1 R SH AH0 N\n"
  "martinez M AA0 R T IY1 N EH0 Z\n"
  "martini M AA0 R T IY1 N IY0\n"
  "martyr M AA1 R T ER0\n"
  "martyrs M AA1 R T ER0 Z\n"
  "marvel M AA1 R V AH0 L\n"
  "marvellous M AA1 R V AH0 L AH0 S\n"
  "marvelous M AA1 R V AH0 L AH0 S\n"
  "marxism M AA1 R K S IH0 Z AH0 M\n"
  "mary M EH1 R IY0\n"
  "maryland M EH1 R AH0 L AH0 N D\n"
  "mas M AA1 Z\n"
  "mascara M AE0 S K EH1 R AH0\n"
  "masculine M AE1 S K Y AH0 L AH0 N\n"
  "masculinity M AE2 S K Y AH0 L IH1 N AH0 T IY0\n"
  "massachusetts M AE2 S AH0 CH UW1 S AH0 T S\n"
  "massacre M AE1 S AH0 K ER0\n"
  "massage M AH0 S AA1 ZH\n"
  "mastered M AE1 S T ER0 D\n"
  "mastering M AE1 S T ER0 IH0 NG\n"
  "masturbation M AE2 S T ER0 B EY1 SH AH0 N\n"
  "mata M AA1 T AH0\n"
  "material M AH0 T IH1 R IY0 AH0 L\n"
  "materially M AH0 T IH1 R IY0 AH0 L IY0\n"
  "materials M AH0 T IH1 R IY0 AH0 L Z\n"
  "maternal M AH0 T ER1 N AH0 L\n"
  "maternity M AH0 T ER1 N IH0 T IY0\n"
  "mathematical M AE2 TH AH0 M AE1 T IH0 K AH0 L\n"
  "mathematics M AE2 TH AH0 M AE1 T IH0 K S\n"
  "mathews M AE1 TH Y UW0 Z\n"
  "matilda M AH0 T IH1 L D AH0\n"
  "matrix M EY1 T R IH0 K S\n"
  "mattered M AE1 T ER0 D\n"
  "matthew M AE1 TH Y UW0\n"
  "matthews M AE1 TH Y UW0 Z\n"
  "mattress M AE1 T R AH0 S\n"
  "mature M AH0 CH UH1 R\n"
  "matured M AH0 T Y UH1 R D\n"
  "maturity M AH0 CH UH1 R AH0 T IY0\n"
  "maui M AW1 IY0\n"
  "maurice M AO0 R IY1 S\n"
  "maverick M AE1 V ER0 IH0 K\n"
  "maxi M AE1 K S IY0\n"
  "maxim M AE1 K S AH0 M\n"
  "maximize M AE1 K S AH0 M AY2 Z\n"
  "maximum M AE1 K S AH0 M AH0 M\n"
  "maxine M AE0 K S IY1 N\n"
  "maya M AY1 AH0\n"
  "maybe M EY1 B IY0\n"
  "maynard M EY1 N ER0 D\n"
  "mayoral M EY1 ER0 AH0 L\n"
  "mayweather M EY1 W EH2 DH ER0\n"
  "mazda M AA1 Z D AH0\n"
  "mba EH1 M B IY1 EY1\n"
  "mc M IH0 K\n"
  "mcbride M AH0 K B R AY1 D\n"
  "mccain M AH0 K EY1 N\n"
  "mccann M AH0 K AE1 N\n"
  "mccarthy M AH0 K AA1 R TH IY0\n"
  "mccartney M AH0 K AA1 R T N IY0\n"
  "mcconnell M AH0 K AA1 N AH0 L\n"
  "mccoy M AH0 K OY1\n"
  "mcdonald M AH0 K D AA1 N AH0 L D\n"
  "mcdonalds M AH0 K D AA1 N AH0 L D Z\n"
  "mcgee M AH0 G IY1\n"
  "mcgill M AH0 G IH1 L\n"
  "mcgrath M AH0 G R AE1 TH\n"
  "mcgraw M AH0 G R AO1\n"
  "mcgregor M AH0 G R EH1 G ER0\n"
  "mcguire M AH0 G W AY1 R\n"
  "mckay M AH0 K EY1\n"
  "mckenna M AH0 K EH1 N AH0\n"
  "mckenzie M AH0 K EH1 N Z IY0\n"
  "mclaren M AH0 K L EH1 R AH0 N\n"
  "mclaughlin M AH0 G L AA1 K L AH0 N\n"
  "mclean M AH0 K L IY1 N\n"
  "mcmahon M AH0 K M EY1 AH0 N\n"
  "mcqueen M AH0 K W IY1 N\n"
  "md EH2 M D IY1\n"
  "mead M IY1 D\n"
  "meaningful M IY1 N IH0 NG F AH0 L\n"
  "meaningless M IY1 N IH0 NG L AH0 S\n"
  "meant M EH1 N T\n"
  "meantime M IY1 N T AY2 M\n"
  "meanwhile M IY1 N W AY2 L\n"
  "measles M IY1 Z AH0 L Z\n"
  "measurement M EH1 ZH ER0 M AH0 N T\n"
  "measurements M EH1 ZH ER0 M AH0 N T S\n"
  "mecca M EH1 K AH0\n"
  "mechanic M AH0 K AE1 N IH0 K\n"
  "mechanical M AH0 K AE1 N IH0 K AH0 L\n"
  "mechanically M AH0 K AE1 N IH0 K L IY0\n"
  "mechanics M AH0 K AE1 N IH0 K S\n"
  "mechanism M EH1 K AH0 N IH2 Z AH0 M\n"
  "mechanisms M EH1 K AH0 N IH2 Z AH0 M Z\n"
  "media M IY1 D IY0 AH0\n"
  "median M IY1 D IY0 AH0 N\n"
  "mediated M IY1 D IY0 EY2 T IH0 D\n"
  "mediation M IY2 D IY0 EY1 SH AH0 N\n"
  "mediator M IY1 D IY0 EY2 T ER0\n"
  "medicaid M EH1 D AH0 K EY2 D\n"
  "medicare M EH1 D AH0 K EH2 R\n"
  "medication M EH2 D AH0 K EY1 SH AH0 N\n"
  "medications M EH2 D AH0 K EY1 SH AH0 N Z\n"
  "medicinal M AH0 D IH1 S AH0 N AH0 L\n"
  "medicine M EH1 D AH0 S AH0 N\n"
  "medicines M EH1 D AH0 S AH0 N Z\n"
  "medieval M IH0 D IY1 V AH0 L\n"
  "medina M AH0 D AY1 N AH0\n"
  "mediocre M IY2 D IY0 OW1 K ER0\n"
  "meditate M EH1 D AH0 T EY2 T\n"
  "meditation M EH2 D AH0 T EY1 SH AH0 N\n"
  "mediterranean M EH2 D AH0 T ER0 EY1 N IY0 AH0 N\n"
  "medium M IY1 D IY0 AH0 M\n"
  "mega M EH1 G AH0\n"
  "megahertz M EH1 G AH0 HH ER0 T S\n"
  "megan M EY1 G AH0 N\n"
  "mei M EY1\n"
  "melancholy M EH1 L AH0 N K AA2 L IY0\n"
  "melanie M EH1 L AH0 N IY0\n"
  "melbourne M EH1 L B ER0 N\n"
  "melinda M AH0 L IH1 N D AH0\n"
  "melissa M AH0 L IH1 S AH0\n"
  "melodies M EH1 L AH0 D IY0 Z\n"
  "melody M EH1 L AH0 D IY0\n"
  "meltdown M EH1 L T D AW2 N\n"
  "memes M EH1 M Z\n"
  "memoir M EH1 M W AA2 R\n"
  "memoirs M EH1 M W AA2 R Z\n"
  "memorabilia M EH2 M ER0 AH0 B IY1 L Y AH0\n"
  "memorable M EH1 M ER0 AH0 B AH0 L\n"
  "memorandum M EH2 M ER0 AE1 N D AH0 M\n"
  "memorial M AH0 M AO1 R IY0 AH0 L\n"
  "memories M EH1 M ER0 IY0 Z\n"
  "memory M EH1 M ER0 IY0\n"
  "menace M EH1 N AH0 S\n"
  "mentioned M EH1 N SH AH0 N D\n"
  "mentioning M EH1 N SH AH0 N IH0 NG\n"
  "mentoring M EH1 N T ER0 IH0 NG\n"
  "menus M EH1 N Y UW0 Z\n"
  "meow M IY0 AW1\n"
  "mercedes M ER0 S EY1 D IY0 Z\n"
  "mercenaries M ER1 S AH0 N EH2 R IY0 Z\n"
  "mercenary M ER1 S AH0 N EH2 R IY0\n"
  "merchandise M ER1 CH AH0 N D AY2 Z\n"
  "merchant M ER1 CH AH0 N T\n"
  "merchants M ER1 CH AH0 N T S\n"
  "merciful M ER1 S IH0 F AH0 L\n"
  "mercury M ER1 K Y ER0 IY0\n"
  "mere M IH1 R\n"
  "meredith M EH1 R IH0 D IH0 TH\n"
  "merely M IH1 R L IY0\n"
  "meridian M ER0 IH1 D IY0 AH0 N\n"
  "merit M EH1 R AH0 T\n"
  "merkel M ER1 K AH0 L\n"
  "merrill M EH1 R AH0 L\n"
  "merry M EH1 R IY0\n"
  "mesa M EY1 S AH0\n"
  "message M EH1 S AH0 JH\n"
  "messages M EH1 S AH0 JH AH0 Z\n"
  "messaging M EH1 S IH0 JH IH0 NG\n"
  "messenger M EH1 S AH0 N JH ER0\n"
  "messiah M AH0 S AY1 AH0\n"
  "meta M IY1 T AH0\n"
  "metabolic M EH2 T AH0 B AA1 L IH0 K\n"
  "metabolism M AH0 T AE1 B AH0 L IH2 Z AH0 M\n"
  "metallic M AH0 T AE1 L IH0 K\n"
  "metaphor M EH1 T AH0 F AO0 R\n"
  "meteor M IY1 T IY0 ER0\n"
  "meteorological M IY2 T IY0 AO2 R AH0 L AA1 JH IH0 K AH0 L\n"
  "meters M IY1 T ER0 Z\n"
  "method M EH1 TH AH0 D\n"
  "methodist M EH1 TH AH0 D AH0 S T\n"
  "methodology M EH2 TH AH0 D AA1 L AH0 JH IY0\n"
  "methods M EH1 TH AH0 D Z\n"
  "metre M IY1 T ER0\n"
  "metres M IY1 T ER0 Z\n"
  "metropolis M AH0 T R AA1 P AH0 L AH0 S\n"
  "metropolitan M EH2 T R AH0 P AA1 L AH0 T AH0 N\n"
  "mexican M EH1 K S AH0 K AH0 N\n"
  "mexicans M EH1 K S IH0 K AH0 N Z\n"
  "mexico M EH1 K S AH0 K OW2\n"
  "meyer M AY1 ER0\n"
  "meyers M AY1 ER0 Z\n"
  "mg EH2 M G IY1\n"
  "mgm EH2 M G IY2 EH1 M\n"
  "mh EH1 M EY1 CH\n"
  "mi M IY1\n"
  "mia M IY1 AH0\n"
  "miami M AY0 AE1 M IY0\n"
  "michael M AY1 K AH0 L\n"
  "michaels M AY1 K AH0 L Z\n"
  "michel M IH0 SH EH1 L\n"
  "michele M IH0 SH EH1 L\n"
  "michelle M IH0 SH EH1 L\n"
  "michigan M IH1 SH IH0 G AH0 N\n"
  "micro M AY1 K R OW2\n"
  "microbial M AY0 K R OW1 B IY0 AH0 L\n"
  "microbiology M AY2 K R OW0 B AY2 AA1 L AH0 JH IY0\n"
  "microphone M AY1 K R AH0 F OW2 N\n"
  "microscope M AY1 K R AH0 S K OW2 P\n"
  "microscopic M AY2 K R AH0 S K AA1 P IH0 K\n"
  "microscopy M AY0 K R AH1 S K AH0 P IY0\n"
  "microsoft M AY1 K R OW2 S AO1 F T\n"
  "microwave M AY1 K R AH0 W EY2 V\n"
  "midday M IH1 D D EY2\n"
  "middlesex M IH1 D AH0 L S EH2 K S\n"
  "middleton M IH1 D AH0 L T AH0 N\n"
  "midget M IH1 JH AH0 T\n"
  "midi M IY1 D IY0\n"
  "midterm M IH1 D T ER2 M\n"
  "midtown M IH1 D T AW2 N\n"
  "midwife M IH1 D W AY2 F\n"
  "migraine M AY1 G R EY2 N\n"
  "migrant M AY1 G R AH0 N T\n"
  "migrants M AY1 G R AH0 N T S\n"
  "migrate M AY1 G R EY2 T\n"
  "migrated M AY1 G R EY2 T IH0 D\n"
  "migrating M AY1 G R EY2 T IH0 NG\n"
  "migration M AY0 G R EY1 SH AH0 N\n"
  "miguel M IH0 G EH1 L\n"
  "mike M AY1 K\n"
  "mikhail M IH0 K EY1 L\n"
  "milan M AH0 L AA1 N\n"
  "mileage M AY1 L AH0 JH\n"
  "milestone M AY1 L S T OW2 N\n"
  "milestones M AY1 L S T OW2 N Z\n"
  "milford M IH1 L F ER0 D\n"
  "militant M IH1 L AH0 T AH0 N T\n"
  "militants M IH1 L AH0 T AH0 N T S\n"
  "military M IH1 L AH0 T EH2 R IY0\n"
  "militia M AH0 L IH1 SH AH0\n"
  "millennial M IH0 L EH1 N IY0 AH0 L\n"
  "millennium M AH0 L EH1 N IY0 AH0 M\n"
  "million M IH1 L Y AH0 N\n"
  "millionaire M IH2 L Y AH0 N EH1 R\n"
  "millionaires M IH2 L Y AH0 N EH1 R Z\n"
  "millions M IH1 L Y AH0 N Z\n"
  "milo M AY1 L OW0\n"
  "mimi M IY1 M IY0\n"
  "mimic M IH1 M IH0 K\n"
  "mina M IY1 N AH0\n"
  "mindful M AY1 N D F AH0 L\n"
  "minecraft M AY1 N K R AE2 F T\n"
  "mini M IH1 N IY0\n"
  "miniature M IH1 N IY0 AH0 CH UH2 R\n"
  "minimal M IH1 N AH0 M AH0 L\n"
  "minimalist M IH1 N AH0 M AH0 L IH0 S T\n"
  "minimize M IH1 N AH0 M AY2 Z\n"
  "minimizing M IH1 N AH0 M AY2 Z IH0 NG\n"
  "minimum M IH1 N AH0 M AH0 M\n"
  "minions M IH1 N Y AH0 N Z\n"
  "ministries M IH1 N IH0 S T R IY0 Z\n"
  "ministry M IH1 N AH0 S T R IY0\n"
  "minneapolis M IH2 N IY0 AE1 P AH0 L IH0 S\n"
  "minnesota M IH2 N IH0 S OW1 T AH0\n"
  "minor M AY1 N ER0\n"
  "minorities M AY0 N AO1 R AH0 T IY0 Z\n"
  "minority M AY0 N AO1 R AH0 T IY0\n"
  "minors M AY1 N ER0 Z\n"
  "minus M AY1 N AH0 S\n"
  "minute M IH1 N AH0 T\n"
  "minutes M IH1 N AH0 T S\n"
  "mir M IH1 R\n"
  "mira M IH1 R AH0\n"
  "miracle M IH1 R AH0 K AH0 L\n"
  "miracles M IH1 R AH0 K AH0 L Z\n"
  "miraculous M ER0 AE1 K Y AH0 L AH0 S\n"
  "mirage M ER0 AA1 ZH\n"
  "miranda M ER0 AE1 N D AH0\n"
  "miriam M IH1 R IY0 AH0 M\n"
  "mirror M IH1 R ER0\n"
  "mirrored M IH1 R ER0 D\n"
  "mirrors M IH1 R ER0 Z\n"
  "mis M IH1 S\n"
  "miscarriage M IH0 S K EH1 R AH0 JH\n"
  "miscellaneous M IH2 S AH0 L EY1 N IY0 AH0 S\n"
  "mischief M IH1 S CH AH0 F\n"
  "misdemeanor M IH2 S D AH0 M IY1 N ER0\n"
  "miserable M IH1 Z ER0 AH0 B AH0 L\n"
  "misery M IH1 Z ER0 IY0\n"
  "misfortune M IH0 S F AO1 R CH AH0 N\n"
  "misguided M IH0 S G AY1 D IH0 D\n"
  "misinformation M IH2 S IH0 N F ER0 M EY1 SH AH0 N\n"
  "misled M IH0 S L EH1 D\n"
  "missile M IH1 S AH0 L\n"
  "missiles M IH1 S AH0 L Z\n"
  "mission M IH1 SH AH0 N\n"
  "missionaries M IH1 SH AH0 N EH2 R IY0 Z\n"
  "missionary M IH1 SH AH0 N EH2 R IY0\n"
  "missions M IH1 SH AH0 N Z\n"
  "mississippi M IH2 S IH0 S IH1 P IY0\n"
  "missouri M AH0 Z UH1 R IY0\n"
  "mistaken M IH0 S T EY1 K AH0 N\n"
  "mistakenly M IH0 S T EY1 K AH0 N L IY0\n"
  "mister M IH1 S T ER0\n"
  "mistress M IH1 S T R AH0 S\n"
  "misunderstanding M IH2 S AH0 N D ER0 S T AE1 N D IH0 NG\n"
  "misunderstood M IH2 S AH0 N D ER0 S T UH1 D\n"
  "misuse M IH0 S Y UW1 Z\n"
  "mitchell M IH1 CH AH0 L\n"
  "mitigate M IH1 T AH0 G EY2 T\n"
  "mitochondrial M AY2 T AH0 K AA1 N D R IY0 AH0 L\n"
  "mitsubishi M IH2 T S UW2 B IY1 SH IY0\n"
  "mixed M IH1 K S T\n"
  "mixer M IH1 K S ER0\n"
  "mixes M IH1 K S AH0 Z\n"
  "mixing M IH1 K S IH0 NG\n"
  "mobile M OW1 B AH0 L\n"
  "mobility M OW0 B IH1 L AH0 T IY0\n"
  "mobilization M OW2 B AH0 L AH0 Z EY1 SH AH0 N\n"
  "mod M AO1 D\n"
  "mode M OW1 D\n"
  "model M AA1 D AH0 L\n"
  "modeled M AA1 D AH0 L D\n"
  "modeling M AA1 D AH0 L IH2 NG\n"
  "modelling M AA1 D AH0 L IH2 NG\n"
  "models M AA1 D AH0 L Z\n"
  "modem M OW1 D AH0 M\n"
  "moderately M AA1 D ER0 AH0 T L IY0\n"
  "moderation M AA2 D ER0 EY1 SH AH0 N\n"
  "moderator M AA1 D ER0 EY2 T ER0\n"
  "modernity M AA0 D ER1 N AH0 T IY0\n"
  "modernization M AA2 D ER0 N AH0 Z EY1 SH AH0 N\n"
  "modest M AA1 D AH0 S T\n"
  "modi M OW1 D IY0\n"
  "modification M AA2 D AH0 F AH0 K EY1 SH AH0 N\n"
  "modifications M AA2 D AH0 F AH0 K EY1 SH AH0 N Z\n"
  "modified M AA1 D AH0 F AY2 D\n"
  "modify M AA1 D AH0 F AY2\n"
  "modifying M AA1 D AH0 F AY2 IH0 NG\n"
  "modular M AA1 JH AH0 L ER0\n"
  "modulation M AA2 JH AH0 L EY1 SH AH0 N\n"
  "module M AA1 JH UW0 L\n"
  "modules M AA1 JH UW0 L Z\n"
  "mohamed M OW0 HH AA1 M EH0 D\n"
  "mohammad M OW0 HH AA1 M EH0 D\n"
  "mohammed M OW0 HH AE1 M IH0 D\n"
  "moi M W AA1\n"
  "mojo M OW1 JH OW0\n"
  "molecular M AH0 L EH1 K Y AH0 L ER0\n"
  "molecule M AA1 L AH0 K Y UW2 L\n"
  "molecules M AA1 L AH0 K Y UW2 L Z\n"
  "molten M OW1 L T AH0 N\n"
  "moment M OW1 M AH0 N T\n"
  "moments M OW1 M AH0 N T S\n"
  "momma M AA1 M AH0\n"
  "mon M OW1 N\n"
  "mona M OW1 N AH0\n"
  "monaco M AA1 N AH0 K OW2\n"
  "monarch M AA1 N AA2 R K\n"
  "monarchy M AA1 N AA0 R K IY0\n"
  "monastery M AA1 N AH0 S T EH2 R IY0\n"
  "mondays M AH1 N D IY0 Z\n"
  "monetary M AA1 N AH0 T EH2 R IY0\n"
  "mongolia M AA0 NG G OW1 L IY0 AH0\n"
  "monica M AA1 N IH0 K AH0\n"
  "monitor M AA1 N AH0 T ER0\n"
  "monitored M AA1 N AH0 T ER0 D\n"
  "monitoring M AA1 N AH0 T ER0 IH0 NG\n"
  "monitors M AA1 N AH0 T ER0 Z\n"
  "monkeys M AH1 NG K IY0 Z\n"
  "mono M OW1 N OW0\n"
  "monologue M AA1 N AH0 L AO2 G\n"
  "monopoly M AH0 N AA1 P AH0 L IY0\n"
  "monoxide M AH0 N AA1 K S AY0 D\n"
  "monroe M AH0 N R OW1\n"
  "monsieur M AH0 S Y ER1\n"
  "monsoon M AA0 N S UW1 N\n"
  "monster M AA1 N S T ER0\n"
  "monsters M AA1 N S T ER0 Z\n"
  "monstrous M AA1 N S T R AH0 S\n"
  "mont M AA1 N T\n"
  "montage M AA0 N T AA1 ZH\n"
  "montana M AA0 N T AE1 N AH0\n"
  "monte M AA1 N T IY0\n"
  "monterey M AA2 N T ER0 EY1\n"
  "montgomery M AA0 N T G AH1 M R IY0\n"
  "montreal M AH2 N T R IY0 AO1 L\n"
  "monty M AO1 N T IY0\n"
  "monument M AA1 N Y UW0 M AH0 N T\n"
  "monumental M AA2 N Y AH0 M EH1 N T AH0 L\n"
  "monuments M AA1 N Y AH0 M AH0 N T S\n"
  "mood M UW1 D\n"
  "moods M UW1 D Z\n"
  "moody M UW1 D IY0\n"
  "moor M UH1 R\n"
  "moose M UW1 S\n"
  "morale M ER0 AE1 L\n"
  "morales M ER0 AE1 L Z\n"
  "morality M ER0 AE1 L AH0 T IY0\n"
  "moran M ER0 AE1 N\n"
  "morbid M AO1 R B AH0 D\n"
  "moreno M AO0 R IY1 N OW0\n"
  "moreover M AO0 R OW1 V ER0\n"
  "morgan M AO1 R G AH0 N\n"
  "moroccan M ER0 AA1 K AH0 N\n"
  "morocco M ER0 AA1 K OW0\n"
  "moron M AO1 R AA2 N\n"
  "morons M AO1 R AA2 N Z\n"
  "morphine M AO1 R F IY0 N\n"
  "morphology M AO0 R F AA1 L AH0 JH IY0\n"
  "morrison M AO1 R IH0 S AH0 N\n"
  "mortality M AO0 R T AE1 L AH0 T IY0\n"
  "mortgage M AO1 R G AH0 JH\n"
  "mortgages M AO1 R G AH0 JH AH0 Z\n"
  "mos M AO1 S\n"
  "mosaic M OW0 Z EY1 IH0 K\n"
  "moses M OW1 Z AH0 S\n"
  "mosque M AA1 S K\n"
  "mosques M AA1 S K S\n"
  "mosquito M AH0 S K IY1 T OW0\n"
  "mosquitoes M AH0 S K IY1 T OW0 Z\n"
  "mostly M OW1 S T L IY0\n"
  "mosul M OW1 S AH0 L\n"
  "motel M OW0 T EH1 L\n"
  "moth M AO1 TH\n"
  "motherfucker M AH1 DH ER0 F AH2 K ER0\n"
  "motherfuckers M AH1 DH ER0 F AH2 K ER0 Z\n"
  "motif M OW0 T IY1 F\n"
  "motifs M OW0 T IY1 F S\n"
  "motivate M OW1 T AH0 V EY2 T\n"
  "motivated M OW1 T AH0 V EY2 T AH0 D\n"
  "motivating M OW1 T AH0 V EY2 T IH0 NG\n"
  "motivation M OW2 T AH0 V EY1 SH AH0 N\n"
  "motivational M OW2 T AH0 V EY1 SH AH0 N AH0 L\n"
  "motivations M OW2 T AH0 V EY1 SH AH0 N Z\n"
  "motive M OW1 T IH0 V\n"
  "motives M OW1 T IH0 V Z\n"
  "moto M OW1 T OW0\n"
  "motor M OW1 T ER0\n"
  "motorcycle M OW1 T ER0 S AY2 K AH0 L\n"
  "motorcycles M OW1 T ER0 S AY2 K AH0 L Z\n"
  "motorists M OW1 T ER0 AH0 S T S\n"
  "motorola M OW2 T ER0 OW1 L AH0\n"
  "motors M OW1 T ER0 Z\n"
  "mould M OW1 L D\n"
  "mountain M AW1 N T AH0 N\n"
  "mountainous M AW1 N T AH0 N AH0 S\n"
  "mountains M AW1 N T AH0 N Z\n"
  "mouse M AW1 S\n"
  "mouths M AW1 DH Z\n"
  "movement M UW1 V M AH0 N T\n"
  "movements M UW1 V M AH0 N T S\n"
  "movies M UW1 V IY0 Z\n"
  "mozambique M OW2 Z AE0 M B IY1 K\n"
  "mozart M OW1 Z AA0 R T\n"
  "mph EH1 M P IY1 EY1 CH\n"
  "mr M IH1 S T ER0\n"
  "mri EH2 M AA2 R AY1\n"
  "mrs M IH1 S IH0 Z\n"
  "ms M IH1 Z\n"
  "mt M AW1 N T\n"
  "mtv EH1 M T IY1 V IY1\n"
  "mu M UW1\n"
  "mueller M Y UW1 L ER0\n"
  "muffin M AH1 F AH0 N\n"
  "muhammad M UH0 HH AA1 M AH0 D\n"
  "muir M Y UH1 R\n"
  "multi M AH1 L T IY0\n"
  "multicultural M AH2 L T IY0 K AH1 L CH ER0 AH0 L\n"
  "multimedia M AH2 L T IY0 M IY1 D IY0 AH0\n"
  "multinational M AH2 L T AY2 N AE1 SH AH0 N AH0 L\n"
  "multiplayer M AH1 L T IY0 P L EY2 ER0\n"
  "multiple M AH1 L T AH0 P AH0 L\n"
  "multiplication M AH2 L T AH0 P L AH0 K EY1 SH AH0 N\n"
  "multiplied M AH1 L T AH0 P L AY2 D\n"
  "multiply M AH1 L T AH0 P L AY2\n"
  "multitude M AH1 L T AH0 T UW2 D\n"
  "mumbai M UH2 M B AY1\n"
  "mundane M AH0 N D EY1 N\n"
  "munich M Y UW1 N IH0 K\n"
  "municipal M Y UW0 N IH1 S AH0 P AH0 L\n"
  "municipalities M Y UW2 N IH0 S AH0 P AE1 L IH0 T IY0 Z\n"
  "municipality M Y UW2 N IH0 S AH0 P AE1 L AH0 T IY0\n"
  "murdered M ER1 D ER0 D\n"
  "murderer M ER1 D ER0 ER0\n"
  "murdering M ER1 D ER0 IH0 NG\n"
  "murdoch M ER1 D AA0 K\n"
  "murray M ER1 IY0\n"
  "muscle M AH1 S AH0 L\n"
  "muscles M AH1 S AH0 L Z\n"
  "muscular M AH1 S K Y AH0 L ER0\n"
  "museum M Y UW0 Z IY1 AH0 M\n"
  "museums M Y UW0 Z IY1 AH0 M Z\n"
  "musically M Y UW1 Z IH0 K L IY0\n"
  "musician M Y UW0 Z IH1 SH AH0 N\n"
  "musicians M Y UW0 Z IH1 SH AH0 N Z\n"
  "muslim M AH1 Z L AH0 M\n"
  "muslims M AH1 Z L AH0 M Z\n"
  "mustache M AH1 S T AE2 SH\n"
  "mustard M AH1 S T ER0 D\n"
  "mutant M Y UW1 T AH0 N T\n"
  "mutants M Y UW1 T AH0 N T S\n"
  "mutiny M Y UW1 T AH0 N IY0\n"
  "myanmar M Y AA1 N M AA1 R\n"
  "myriad M IH1 R IY0 AH0 D\n"
  "myrtle M ER1 T AH0 L\n"
  "myspace M AY1 S P EY2 S\n"
  "mysteries M IH1 S T ER0 IY0 Z\n"
  "mysterious M IH0 S T IH1 R IY0 AH0 S\n"
  "mysteriously M IH2 S T IH1 R IY0 AH0 S L IY0\n"
  "mythology M AH0 TH AA1 L AH0 JH IY2\n"
  "n EH1 N\n"
  "na N AA1\n"
  "nadal N AA0 D AE1 L\n"
  "nadia N AE1 D Y AH0\n"
  "nadine N AH0 D IY1 N\n"
  "nah N AA1\n"
  "nairobi N AY2 R OW1 B IY0\n"
  "naive N AY2 IY1 V\n"
  "naked N EY1 K AH0 D\n"
  "namibia N AH0 M IH1 B IY0 AH0\n"
  "nana N AE1 N AH0\n"
  "naomi N EY0 OW1 M IY0\n"
  "napa N AE1 P AH0\n"
  "naples N EY1 P AH0 L Z\n"
  "napoleon N AH0 P OW1 L IY0 AH0 N\n"
  "napoli N AE1 P AH0 L IY0\n"
  "narrated N EH1 R EY2 T IH0 D\n"
  "narration N EH0 R EY1 SH AH0 N\n"
  "narrative N AE1 R AH0 T IH0 V\n"
  "narratives N AE1 R AH0 T IH0 V Z\n"
  "narrator N EH1 R EY0 T ER0\n"
  "narrowed N EH1 R OW0 D\n"
  "narrower N EH1 R OW0 ER0\n"
  "narrowing N EH1 R OW0 IH0 NG\n"
  "narrowly N EH1 R OW0 L IY0\n"
  "nasa N AE1 S AH0\n"
  "nasal N EY1 Z AH0 L\n"
  "nascar N AE1 S K AA2 R\n"
  "nasdaq N AE1 Z D AE0 K\n"
  "natal N EY1 T AH0 L\n"
  "natalie N AE1 T AH0 L IY0\n"
  "natasha N AH0 T AA1 SH AH0\n"
  "nathan N EY1 TH AH0 N\n"
  "nathaniel N AH0 TH AE1 N Y AH0 L\n"
  "national N AE1 SH AH0 N AH0 L\n"
  "nationalism N AE1 SH AH0 N AH0 L IH2 Z AH0 M\n"
  "nationalist N AE1 SH AH0 N AH0 L AH0 S T\n"
  "nationalists N AE1 SH AH0 N AH0 L IH0 S T S\n"
  "nationalities N AE2 SH AH0 N AE1 L IH0 T IY0 Z\n"
  "nationality N AE2 SH AH0 N AE1 L AH0 T IY0\n"
  "nationally N AE1 SH AH0 N AH0 L IY0\n"
  "nationals N AE1 SH AH0 N AH0 L Z\n"
  "native N EY1 T IH0 V\n"
  "natives N EY1 T IH0 V Z\n"
  "nato N EY1 T OW0\n"
  "nature N EY1 CH ER0\n"
  "nautical N AO1 T AH0 K AH0 L\n"
  "navajo N AA1 V AH0 HH OW2\n"
  "naval N EY1 V AH0 L\n"
  "navigate N AE1 V AH0 G EY2 T\n"
  "navigating N AE1 V AH0 G EY2 T IH0 NG\n"
  "navigation N AE1 V AH0 G EY1 SH AH0 N\n"
  "navigator N AE1 V AH0 G EY2 T ER0\n"
  "nazi N AA1 T S IY0\n"
  "nazis N AA1 T S IY0 Z\n"
  "nba EH1 N B IY2 EY1\n"
  "nbc EH1 N B IY2 S IY1\n"
  "near N IH1 R\n"
  "nearby N IH1 R B AY1\n"
  "nearer N IH1 R ER0\n"
  "nearest N IH1 R AH0 S T\n"
  "nearing N IH1 R IH0 NG\n"
  "nearly N IH1 R L IY0\n"
  "nebraska N AH0 B R AE1 S K AH0\n"
  "necessarily N EH2 S AH0 S EH1 R AH0 L IY0\n"
  "necessary N EH1 S AH0 S EH2 R IY0\n"
  "necessities N AH0 S EH1 S IH0 T IY0 Z\n"
  "necessity N AH0 S EH1 S AH0 T IY0\n"
  "necklace N EH1 K L AH0 S\n"
  "needless N IY1 D L AH0 S\n"
  "negative N EH1 G AH0 T IH0 V\n"
  "negatively N EH1 G AH0 T IH0 V L IY0\n"
  "negatives N EH1 G AH0 T IH0 V Z\n"
  "negativity N EH2 G AH0 T IH1 V AH0 T IY0\n"
  "neglect N AH0 G L EH1 K T\n"
  "neglected N AH0 G L EH1 K T AH0 D\n"
  "negligence N EH1 G L AH0 JH AH0 N S\n"
  "negligent N EH1 G L AH0 JH AH0 N T\n"
  "negligible N EH1 G L AH0 JH AH0 B AH0 L\n"
  "negotiate N AH0 G OW1 SH IY0 EY2 T\n"
  "negotiated N AH0 G OW1 SH IY0 EY2 T AH0 D\n"
  "negotiating N IH0 G OW1 SH IY0 EY2 T IH0 NG\n"
  "negotiation N IH0 G OW2 SH IY0 EY1 SH AH0 N\n"
  "negotiations N AH0 G OW2 SH IY0 EY1 SH AH0 N Z\n"
  "negro N IY1 G R OW0\n"
  "neighborhood N EY1 B ER0 HH UH2 D\n"
  "neighborhoods N EY1 B ER0 HH UH2 D Z\n"
  "neighboring N EY1 B ER0 IH0 NG\n"
  "neighbour N EY1 B ER0\n"
  "neighbourhood N EY1 B ER0 HH UH2 D\n"
  "neighbourhoods N EY1 B ER0 HH UH2 D Z\n"
  "neighbouring N EY1 B ER0 IH0 NG\n"
  "neighbours N EY1 B ER0 Z\n"
  "nemesis N EH1 M AH0 S IH0 S\n"
  "neon N IY1 AA0 N\n"
  "nepal N AH0 P AO1 L\n"
  "nephew N EH1 F Y UW0\n"
  "nephews N EH1 F Y UW0 Z\n"
  "nero N IH1 R OW0\n"
  "nes N EH1 S\n"
  "netanyahu N EH2 T AH0 N Y AA1 HH UW2\n"
  "netherlands N EH1 DH ER0 L AH0 N D Z\n"
  "network N EH1 T W ER2 K\n"
  "networking N EH1 T W ER2 K IH0 NG\n"
  "networks N EH1 T W ER2 K S\n"
  "neural N UH1 R AH0 L\n"
  "neurological N UH2 R AH0 L AA1 JH IH0 K AH0 L\n"
  "neurons N UH1 R AA0 N Z\n"
  "neuroscience N Y UH1 R OW0 S AY2 AH0 N S\n"
  "neutral N UW1 T R AH0 L\n"
  "neutrality N UW0 T R AE1 L AH0 T IY0\n"
  "neutron N UW1 T R AA2 N\n"
  "nevada N AH0 V AA1 D AH0\n"
  "nevertheless N EH2 V ER0 DH AH0 L EH1 S\n"
  "newark N UW1 ER0 K\n"
  "newcastle N UW1 K AE2 S AH0 L\n"
  "newcomer N UW1 K AH2 M ER0\n"
  "newcomers N UW1 K AH2 M ER0 Z\n"
  "newer N UW1 ER0\n"
  "newest N UW1 AH0 S T\n"
  "newfoundland N UW1 F AH0 N D L AH0 N D\n"
  "newman N UW1 M AH0 N\n"
  "newsletter N UW1 Z L EH2 T ER0\n"
  "newspaper N UW1 Z P EY2 P ER0\n"
  "newspapers N UW1 Z P EY2 P ER0 Z\n"
  "nfc EH1 N EH1 F S IY1\n"
  "nfl EH1 N EH2 F EH1 L\n"
  "ng EH1 NG\n"
  "ngo EH0 NG G OW1\n"
  "ngos EH0 NG G OW1 Z\n"
  "ni N IY1\n"
  "niagara N AY0 AE1 G R AH0\n"
  "nicaragua N IH2 K ER0 AA1 G W AH0\n"
  "nicest N AY1 S IH0 S T\n"
  "nicholas N IH1 K AH0 L AH0 S\n"
  "nichols N IH1 K AH0 L Z\n"
  "nicholson N IH1 K AH0 L S AH0 N\n"
  "nickel N IH1 K AH0 L\n"
  "nicki N IH1 K IY0\n"
  "nico N IY1 K OW0\n"
  "nicola N IH0 K OW1 L AA0\n"
  "nicolas N IH1 K AH0 L AH0 S\n"
  "nicotine N IH1 K AH0 T IY2 N\n"
  "nielsen N IY1 L S AH0 N\n"
  "nigel N AY1 JH AH0 L\n"
  "nigeria N AY0 JH IH1 R IY0 AH0\n"
  "nigerian N AY0 JH IH1 R IY0 AH0 N\n"
  "nightclub N AY1 T K L AH2 B\n"
  "nighttime N AY1 T T AY2 M\n"
  "nike N AY1 K IY0\n"
  "nikki N IH1 K IY0\n"
  "nikon N AY1 K AA2 N\n"
  "nina N IY1 N AH0\n"
  "nine N AY1 N\n"
  "niner N AY1 N ER0\n"
  "nineteen N AY1 N T IY1 N\n"
  "nineteenth N AY1 N T IY1 N TH\n"
  "ninety N AY1 N T IY0\n"
  "ninja N IH1 N JH AH0\n"
  "nino N IY1 N OW0\n"
  "ninth N AY1 N TH\n"
  "nirvana N IH0 R V AA1 N AH0\n"
  "nissan N IY1 S AA0 N\n"
  "nitrate N AY1 T R EY2 T\n"
  "nitrogen N AY1 T R AH0 JH AH0 N\n"
  "noah N OW1 AH0\n"
  "nobel N OW0 B EH1 L\n"
  "nobility N OW0 B IH1 L AH0 T IY0\n"
  "noble N OW1 B AH0 L\n"
  "nobles N OW1 B AH0 L Z\n"
  "nobody N OW1 B AA2 D IY2\n"
  "nodded N AA1 D AH0 D\n"
  "noisy N OY1 Z IY0\n"
  "nokia N OW1 K IY0 AH0\n"
  "nolan N OW1 L AH0 N\n"
  "nominal N AA1 M AH0 N AH0 L\n"
  "nominate N AA1 M AH0 N AH0 T\n"
  "nominated N AA1 M AH0 N EY2 T AH0 D\n"
  "nomination N AA2 M AH0 N EY1 SH AH0 N\n"
  "nominations N AA2 M AH0 N EY1 SH AH0 N Z\n"
  "nominee N AA2 M AH0 N IY1\n"
  "nominees N AA2 M AH0 N IY1 Z\n"
  "non N AA1 N\n"
  "none N AH1 N\n"
  "nonetheless N AH2 N DH AH0 L EH1 S\n"
  "nonfiction N AA0 N F IH1 K SH AH0 N\n"
  "nonlinear N AA0 N L IH1 N IY2 ER0\n"
  "nonprofit N AA0 N P R AA1 F AH0 T\n"
  "nonsense N AA1 N S EH0 N S\n"
  "nonstop N AA2 N S T AA1 P\n"
  "noodle N UW1 D AH0 L\n"
  "noodles N UW1 D AH0 L Z\n"
  "nora N AO1 R AH0\n"
  "norfolk N AO1 R F AH0 K\n"
  "norma N AO1 R M AH0\n"
  "normalized N AO1 R M AH0 L AY2 Z D\n"
  "norman N AO1 R M AH0 N\n"
  "normandy N AO1 R M AH0 N D IY0\n"
  "norwegian N AO2 R W IY1 JH AH0 N\n"
  "nostalgia N AO0 S T AE1 L JH AH0\n"
  "nostalgic N AO0 S T AE1 L JH IH0 K\n"
  "notable N OW1 T AH0 B AH0 L\n"
  "notably N OW1 T AH0 B L IY0\n"
  "notation N OW0 T EY1 SH AH0 N\n"
  "notebook N OW1 T B UH2 K\n"
  "noteworthy N OW1 T W ER2 DH IY0\n"
  "nothing N AH1 TH IH0 NG\n"
  "notice N OW1 T AH0 S\n"
  "noticeable N OW1 T AH0 S AH0 B AH0 L\n"
  "noticeably N OW1 T IH0 S AH0 B L IY0\n"
  "noticed N OW1 T AH0 S T\n"
  "notices N OW1 T AH0 S AH0 Z\n"
  "noticing N OW1 T IH0 S IH0 NG\n"
  "notification N OW2 T AH0 F AH0 K EY1 SH AH0 N\n"
  "notifications N OW2 T AH0 F AH0 K EY1 SH AH0 N Z\n"
  "notified N OW1 T AH0 F AY2 D\n"
  "notify N OW1 T AH0 F AY2\n"
  "notorious N OW0 T AO1 R IY0 AH0 S\n"
  "notoriously N OW0 T AO1 R IY0 AH0 S L IY0\n"
  "notre N OW1 T R AH0\n"
  "nov N OW1 V\n"
  "nova N OW1 V AH0\n"
  "novak N OW1 V AE0 K\n"
  "novel N AA1 V AH0 L\n"
  "novelist N AA1 V AH0 L AH0 S T\n"
  "novels N AA1 V AH0 L Z\n"
  "novelty N AA1 V AH0 L T IY0\n"
  "november N OW0 V EH1 M B ER0\n"
  "novice N AA1 V AH0 S\n"
  "nowadays N AW1 AH0 D EY2 Z\n"
  "nowhere N OW1 W EH2 R\n"
  "npr EH1 N P IY1 AA1 R\n"
  "nuanced N UW1 AA0 N S T\n"
  "nuclear N UW1 K L IY0 ER0\n"
  "nucleus N UW1 K L IY0 AH0 S\n"
  "nuggets N AH1 G AH0 T S\n"
  "nuisance N UW1 S AH0 N S\n"
  "numb N AH1 M\n"
  "numbered N AH1 M B ER0 D\n"
  "numbering N AH1 M B ER0 IH0 NG\n"
  "nutrient N UW1 T R IY0 AH0 N T\n"
  "nutrients N UW1 T R IY0 AH0 N T S\n"
  "nutrition N UW0 T R IH1 SH AH0 N\n"
  "nutritional N UW0 T R IH1 SH AH0 N AH0 L\n"
  "nvidia EH1 N V IH1 D IY0 AH0\n"
  "nye N AY1\n"
  "nylon N AY1 L AA2 N\n"
  "nypd EH2 N W AY1 P IY2 D IY2\n"
  "oakland OW1 K L AH0 N D\n"
  "oasis OW0 EY1 S IH0 S\n"
  "obama OW2 B AA1 M AH0\n"
  "obamacare OW2 B AA1 M AH0 K EH2 R\n"
  "obedience OW0 B IY1 D IY0 AH0 N S\n"
  "obese OW0 B IY1 S\n"
  "obesity OW0 B IY1 S AH0 T IY0\n"
  "obey OW0 B EY1\n"
  "obituary OW0 B IH1 CH UW0 EH2 R IY0\n"
  "objected AH0 B JH EH1 K T AH0 D\n"
  "objection AH0 B JH EH1 K SH AH0 N\n"
  "objections AH0 B JH EH1 K SH AH0 N Z\n"
  "objective AH0 B JH EH1 K T IH0 V\n"
  "objectives AH0 B JH EH1 K T IH0 V Z\n"
  "obligated AA1 B L AH0 G EY2 T IH0 D\n"
  "obligation AA2 B L AH0 G EY1 SH AH0 N\n"
  "obligations AA2 B L AH0 G EY1 SH AH0 N Z\n"
  "obligatory AH0 B L IH1 G AH0 T AO2 R IY0\n"
  "obliged AH0 B L AY1 JH D\n"
  "oblivion AH0 B L IH1 V IY0 AH0 N\n"
  "oblivious AH0 B L IH1 V IY0 AH0 S\n"
  "obnoxious AA0 B N AA1 K SH AH0 S\n"
  "obscure AH0 B S K Y UH1 R\n"
  "observation AA2 B Z ER0 V EY1 SH AH0 N\n"
  "observations AA2 B Z ER0 V EY1 SH AH0 N Z\n"
  "observatory AH0 B Z ER1 V AH0 T AO2 R IY0\n"
  "observe AH0 B Z ER1 V\n"
  "observed AH0 B Z ER1 V D\n"
  "observer AH0 B Z ER1 V ER0\n"
  "observers AH0 B Z ER1 V ER0 Z\n"
  "observes AH0 B Z ER1 V Z\n"
  "observing AH0 B Z ER1 V IH0 NG\n"
  "obsessed AH0 B S EH1 S T\n"
  "obsession AH0 B S EH1 SH AH0 N\n"
  "obsessive AH0 B S EH1 S IH0 V\n"
  "obsolete AA1 B S AH0 L IY2 T\n"
  "obstacle AA1 B S T AH0 K AH0 L\n"
  "obstacles AA1 B S T AH0 K AH0 L Z\n"
  "obstruction AH0 B S T R AH1 K SH AH0 N\n"
  "obtain AH0 B T EY1 N\n"
  "obtained AH0 B T EY1 N D\n"
  "obtaining AH0 B T EY1 N IH0 NG\n"
  "obvious AA1 B V IY0 AH0 S\n"
  "obviously AA1 B V IY0 AH0 S L IY0\n"
  "occasion AH0 K EY1 ZH AH0 N\n"
  "occasional AH0 K EY1 ZH AH0 N AH0 L\n"
  "occasionally AH0 K EY1 ZH AH0 N AH0 L IY0\n"
  "occasions AH0 K EY1 ZH AH0 N Z\n"
  "occult AH0 K AH1 L T\n"
  "occupancy AA1 K Y AH0 P AH0 N S IY0\n"
  "occupants AA1 K Y AH0 P AH0 N T S\n"
  "occupation AA2 K Y AH0 P EY1 SH AH0 N\n"
  "occupational AA0 K Y AH0 P EY1 SH AH0 N AH0 L\n"
  "occupations AA2 K Y AH0 P EY1 SH AH0 N Z\n"
  "occupied AA1 K Y AH0 P AY2 D\n"
  "occupies AA1 K Y AH0 P AY2 Z\n"
  "occupy AA1 K Y AH0 P AY2\n"
  "occupying AA1 K Y AH0 P AY2 IH0 NG\n"
  "occur AH0 K ER1\n"
  "occurred AH0 K ER1 D\n"
  "occurrence AH0 K ER1 AH0 N S\n"
  "occurrences AH0 K ER1 AH0 N S IH0 Z\n"
  "occurring AH0 K ER1 IH0 NG\n"
  "occurs AH0 K ER1 Z\n"
  "ocean OW1 SH AH0 N\n"
  "oceanic OW2 SH IY0 AE1 N IH0 K\n"
  "oceans OW1 SH AH0 N Z\n"
  "oct AO1 K T\n"
  "octopus AA1 K T AH0 P UH2 S\n"
  "odor OW1 D ER0\n"
  "odyssey AA1 D AH0 S IY0\n"
  "oecd OW2 IY2 S IY2 D IY1\n"
  "ofc OW1 EH1 F S IY1\n"
  "offend AH0 F EH1 N D\n"
  "offended AH0 F EH1 N D AH0 D\n"
  "offender AH0 F EH1 N D ER0\n"
  "offenders AH0 F EH1 N D ER0 Z\n"
  "offending AH0 F EH1 N D IH0 NG\n"
  "offense AH0 F EH1 N S\n"
  "offenses AH0 F EH1 N S IH0 Z\n"
  "offensive AH0 F EH1 N S IH0 V\n"
  "offered AO1 F ER0 D\n"
  "offering AO1 F ER0 IH0 NG\n"
  "offerings AO1 F ER0 IH0 NG Z\n"
  "offices AO1 F AH0 S AH0 Z\n"
  "official AH0 F IH1 SH AH0 L\n"
  "officially AH0 F IH1 SH AH0 L IY0\n"
  "officials AH0 F IH1 SH AH0 L Z\n"
  "offline AO1 F L AY2 N\n"
  "offset AO0 F S EH1 T\n"
  "often AO1 F AH0 N\n"
  "oh OW1\n"
  "ohh OW1\n"
  "ohio OW0 HH AY1 OW0\n"
  "ok OW1 K EY1\n"
  "okay OW2 K EY1\n"
  "oklahoma OW2 K L AH0 HH OW1 M AH0\n"
  "oldest OW1 L D AH0 S T\n"
  "olga OW1 L G AH0\n"
  "olivia OW0 L IH1 V IY0 AH0\n"
  "olivier OW2 L IH1 V IY2 EY2\n"
  "olsen OW1 L S AH0 N\n"
  "olson OW1 L S AH0 N\n"
  "olympia OW0 L IH1 M P IY0 AH0\n"
  "olympian OW0 L IH1 M P IY0 AH0 N\n"
  "olympic OW0 L IH1 M P IH0 K\n"
  "olympics OW0 L IH1 M P IH0 K S\n"
  "olympus OW0 L IH1 M P AH0 S\n"
  "om AO1 M\n"
  "omaha OW1 M AH0 HH AA2\n"
  "oman OW0 M AA1 N\n"
  "omar OW1 M AA0 R\n"
  "omega OW0 M EH1 G AH0\n"
  "ominous AA1 M AH0 N AH0 S\n"
  "omission OW0 M IH1 SH AH0 N\n"
  "omitted OW0 M IH1 T AH0 D\n"
  "onboard AA1 N B AO2 R D\n"
  "oncology AA0 NG K AA1 L AH0 JH IY0\n"
  "one W AH1 N\n"
  "oneself W AH2 N S EH1 L F\n"
  "ongoing AA1 N G OW2 IH0 NG\n"
  "onion AH1 N Y AH0 N\n"
  "onions AH1 N Y AH0 N Z\n"
  "online AO1 N L AY2 N\n"
  "onstage AA2 N S T EY1 JH\n"
  "ontario AA0 N T EH1 R IY0 OW0\n"
  "onward AO1 N W ER0 D\n"
  "onwards AA1 N W ER0 D Z\n"
  "oooh UW1\n"
  "opaque OW0 P EY1 K\n"
  "open OW1 P AH0 N\n"
  "opened OW1 P AH0 N D\n"
  "opener OW1 P AH0 N ER0\n"
  "opening OW1 P AH0 N IH0 NG\n"
  "openings OW1 P AH0 N IH0 NG Z\n"
  "openly OW1 P AH0 N L IY0\n"
  "openness OW1 P AH0 N N AH0 S\n"
  "opens OW1 P AH0 N Z\n"
  "opera AA1 P R AH0\n"
  "operated AA1 P ER0 EY2 T AH0 D\n"
  "operation AA2 P ER0 EY1 SH AH0 N\n"
  "operative AA1 P ER0 AH0 T IH0 V\n"
  "operatives AA1 P ER0 AH0 T IH0 V Z\n"
  "operator AA1 P ER0 EY2 T ER0\n"
  "operators AA1 P ER0 EY2 T ER0 Z\n"
  "opinion AH0 P IH1 N Y AH0 N\n"
  "opinions AH0 P IH1 N Y AH0 N Z\n"
  "opium OW1 P IY0 AH0 M\n"
  "opponent AH0 P OW1 N AH0 N T\n"
  "opponents AH0 P OW1 N AH0 N T S\n"
  "opportunities AA2 P ER0 T UW1 N AH0 T IY0 Z\n"
  "opportunity AA2 P ER0 T UW1 N AH0 T IY0\n"
  "oppose AH0 P OW1 Z\n"
  "opposed AH0 P OW1 Z D\n"
  "opposes AH0 P OW1 Z IH0 Z\n"
  "opposing AH0 P OW1 Z IH0 NG\n"
  "opposite AA1 P AH0 Z AH0 T\n"
  "opposition AA2 P AH0 Z IH1 SH AH0 N\n"
  "oppressed AH0 P R EH1 S T\n"
  "oppression AH0 P R EH1 SH AH0 N\n"
  "oppressive AH0 P R EH1 S IH0 V\n"
  "oprah OW1 P R AH0\n"
  "optimal AA1 P T AH0 M AH0 L\n"
  "optimism AA1 P T AH0 M IH2 Z AH0 M\n"
  "optimistic AA2 P T AH0 M IH1 S T IH0 K\n"
  "optimization AA0 P T AH0 M AH0 Z EY1 SH AH0 N\n"
  "optimize AA1 P T AH0 M AY2 Z\n"
  "optimized AA1 P T AH0 M AY2 Z D\n"
  "optimum AA1 P T AH0 M AH0 M\n"
  "oracle AO1 R AH0 K AH0 L\n"
  "orange AO1 R AH0 N JH\n"
  "oranges AO1 R AH0 N JH AH0 Z\n"
  "orbit AO1 R B AH0 T\n"
  "orbital AO1 R B AH0 T AH0 L\n"
  "orbiting AO1 R B AH0 T IH0 NG\n"
  "orbits AO1 R B AH0 T S\n"
  "orchard AO1 R CH ER0 D\n"
  "orchestra AO1 R K AH0 S T R AH0\n"
  "orchestral AO0 R K EH1 S T R AH0 L\n"
  "orchestrated AO1 R K IH0 S T R EY2 T IH0 D\n"
  "orchid AO1 R K AH0 D\n"
  "ordered AO1 R D ER0 D\n"
  "ordering AO1 R D ER0 IH0 NG\n"
  "ordinance AO1 R D AH0 N AH0 N S\n"
  "ordinarily AO2 R D AH0 N EH1 R AH0 L IY0\n"
  "ordinary AO1 R D AH0 N EH2 R IY0\n"
  "ordination AO2 R D AH0 N EY1 SH AH0 N\n"
  "ordnance AO1 R D N AH0 N S\n"
  "oregon AO1 R AH0 G AH0 N\n"
  "organ AO1 R G AH0 N\n"
  "organisation AO2 R G AH0 N IH0 Z EY1 SH AH0 N\n"
  "organisations AO2 R G AH0 N IH0 Z EY1 SH AH0 N Z\n"
  "organism AO1 R G AH0 N IH2 Z AH0 M\n"
  "organisms AO1 R G AH0 N IH2 Z AH0 M Z\n"
  "organization AO2 R G AH0 N AH0 Z EY1 SH AH0 N\n"
  "organizational AO2 R G AH0 N AH0 Z EY1 SH AH0 N AH0 L\n"
  "organizations AO2 R G AH0 N AH0 Z EY1 SH AH0 N Z\n"
  "organize AO1 R G AH0 N AY2 Z\n"
  "organized AO1 R G AH0 N AY2 Z D\n"
  "organizer AO1 R G AH0 N AY2 Z ER0\n"
  "organizers AO1 R G AH0 N AY2 Z ER0 Z\n"
  "organizing AO1 R G AH0 N AY2 Z IH0 NG\n"
  "organs AO1 R G AH0 N Z\n"
  "orgasm AO1 R G AE0 Z AH0 M\n"
  "origin AO1 R AH0 JH AH0 N\n"
  "original ER0 IH1 JH AH0 N AH0 L\n"
  "originality ER0 IH2 JH AH0 N AE1 L IH0 T IY0\n"
  "originally ER0 IH1 JH AH0 N AH0 L IY0\n"
  "originals ER0 IH1 JH AH0 N AH0 L Z\n"
  "originate ER0 IH1 JH AH0 N EY2 T\n"
  "originated ER0 IH1 JH AH0 N EY2 T AH0 D\n"
  "originating ER0 IH1 JH AH0 N EY2 T IH0 NG\n"
  "origins AO1 R AH0 JH IH0 N Z\n"
  "orioles AO1 R IY0 OW2 L Z\n"
  "orion OW0 R AY1 AH0 N\n"
  "ornament AO1 R N AH0 M AH0 N T\n"
  "ornamental AO2 R N AH0 M EH1 N T AH0 L\n"
  "ornaments AO1 R N AH0 M AH0 N T S\n"
  "orphan AO1 R F AH0 N\n"
  "orphanage AO1 R F AH0 N AH0 JH\n"
  "orphans AO1 R F AH0 N Z\n"
  "orthodox AO1 R TH AH0 D AA2 K S\n"
  "orthodoxy AO1 R TH AH0 D AA2 K S IY0\n"
  "ortiz AO2 R T IY1 Z\n"
  "os AA1 S\n"
  "osaka OW0 S AA1 K AH0\n"
  "osama OW0 S AA1 M AH0\n"
  "osborne AO1 Z B AO2 R N\n"
  "oscar AO1 S K ER0\n"
  "oscars AO1 S K ER0 Z\n"
  "oslo AA1 Z L OW0\n"
  "ostensibly AA0 S T EH1 N S AH0 B L IY0\n"
  "oswald AO1 Z W AO0 L D\n"
  "ot AO1 T\n"
  "otis OW1 T IH0 S\n"
  "ottawa AA1 T AH0 W AA2\n"
  "ottoman AA1 T AH0 M AH0 N\n"
  "ou UW1\n"
  "ourselves AW0 ER0 S EH1 L V Z\n"
  "out AW1 T\n"
  "outbreak AW1 T B R EY2 K\n"
  "outbreaks AW1 T B R EY2 K S\n"
  "outcome AW1 T K AH2 M\n"
  "outcomes AW1 T K AH2 M Z\n"
  "outline AW1 T L AY2 N\n"
  "outlined AW1 T L AY2 N D\n"
  "outlines AW1 T L AY2 N Z\n"
  "outlining AW1 T L AY2 N IH0 NG\n"
  "outnumbered AW2 T N AH1 M B ER0 D\n"
  "outputs AW1 T P UH2 T S\n"
  "outrage AW1 T R EY2 JH\n"
  "outraged AW1 T R EY2 JH D\n"
  "outrageous AW0 T R EY1 JH AH0 S\n"
  "outsiders AW0 T S AY1 D ER0 Z\n"
  "outskirts AW1 T S K ER2 T S\n"
  "outspoken AW1 T S P OW1 K AH0 N\n"
  "outta UW1 T AH0\n"
  "outward AW1 T W ER0 D\n"
  "oval OW1 V AH0 L\n"
  "ovarian OW0 V EH1 R IY2 AH0 N\n"
  "ovation OW0 V EY1 SH AH0 N\n"
  "oven AH1 V AH0 N\n"
  "over OW1 V ER0\n"
  "overboard OW1 V ER0 B AO2 R D\n"
  "overcome OW1 V ER0 K AH2 M\n"
  "overcoming OW1 V ER0 K AH2 M IH0 NG\n"
  "overdose OW1 V ER0 D OW2 S\n"
  "overheard OW1 V ER0 HH ER1 D\n"
  "overrated OW2 V ER0 R EY1 T IH0 D\n"
  "override OW1 V ER0 R AY2 D\n"
  "overrun OW1 V ER0 R AH2 N\n"
  "overseas OW1 V ER0 S IY1 Z\n"
  "oversees OW1 V ER0 S IY2 Z\n"
  "overtime OW1 V ER0 T AY2 M\n"
  "overturned OW1 V ER0 T ER2 N D\n"
  "owen OW1 AH0 N\n"
  "owens OW1 AH0 N Z\n"
  "owl AW1 L\n"
  "owls AW1 L Z\n"
  "oxford AA1 K S F ER0 D\n"
  "oxidation AA2 K S AH0 D EY1 SH AH0 N\n"
  "oxygen AA1 K S AH0 JH AH0 N\n"
  "ozone OW1 Z OW2 N\n"
  "p P IY1\n"
  "pa P AA1\n"
  "pablo P AA1 B L OW0\n"
  "pacers P EY1 S ER0 Z\n"
  "pacific P AH0 S IH1 F IH0 K\n"
  "packaging P AE1 K IH0 JH IH0 NG\n"
  "packard P AE1 K ER0 D\n"
  "packet P AE1 K AH0 T\n"
  "packets P AE1 K IH0 T S\n"
  "pagan P EY1 G AH0 N\n"
  "pageant P AE1 JH AH0 N T\n"
  "painful P EY1 N F AH0 L\n"
  "painfully P EY1 N F AH0 L IY0\n"
  "paisley P EY1 Z L IY0\n"
  "pajamas P AH0 JH AA1 M AH0 Z\n"
  "pakistani P AE2 K IH0 S T AE1 N IY0\n"
  "palace P AE1 L AH0 S\n"
  "palaces P AE1 L AH0 S AH0 Z\n"
  "palate P AE1 L AH0 T\n"
  "palestine P AE1 L AH0 S T AY2 N\n"
  "palestinian P AE2 L IH0 S T IH1 N IY0 AH0 N\n"
  "palestinians P AE2 L IH0 S T IH1 N IY0 AH0 N Z\n"
  "palette P AE1 L AH0 T\n"
  "palm P AA1 M\n"
  "palmer P AA1 M ER0\n"
  "palms P AA1 M Z\n"
  "pals P AE1 L Z\n"
  "pamela P AE1 M AH0 L AH0\n"
  "pamphlet P AE1 M F L AH0 T\n"
  "panama P AE1 N AH0 M AA2\n"
  "pancreatic P AE2 N K R IY0 AE1 T IH0 K\n"
  "panda P AE1 N D AH0\n"
  "pandora P AE0 N D AO1 R AH0\n"
  "panel P AE1 N AH0 L\n"
  "panels P AE1 N AH0 L Z\n"
  "panorama P AE2 N ER0 AE1 M AH0\n"
  "panther P AE1 N TH ER0\n"
  "panthers P AE1 N TH ER0 Z\n"
  "panties P AE1 N T IY0 Z\n"
  "paolo P AW1 L OW0\n"
  "papa P AA1 P AH2\n"
  "papal P EY1 P AH0 L\n"
  "paperback P EY1 P ER0 B AE2 K\n"
  "papers P EY1 P ER0 Z\n"
  "paperwork P EY1 P ER0 W ER2 K\n"
  "papua P AE1 P Y UW0 AH0\n"
  "para P EH1 R AH0\n"
  "parachute P EH1 R AH0 SH UW2 T\n"
  "parade P ER0 EY1 D\n"
  "parades P ER0 EY1 D Z\n"
  "paradigm P EH1 R AH0 D AY2 M\n"
  "paradise P EH1 R AH0 D AY2 S\n"
  "paradox P EH1 R AH0 D AA2 K S\n"
  "paragraph P AE1 R AH0 G R AE2 F\n"
  "paragraphs P AE1 R AH0 G R AE2 F S\n"
  "parallel P EH1 R AH0 L EH2 L\n"
  "parallels P EH1 R AH0 L EH2 L Z\n"
  "paralysis P ER0 AE1 L AH0 S AH0 S\n"
  "paralyzed P EH1 R AH0 L AY2 Z D\n"
  "paramedics P EH2 R AH0 M EH1 D IH0 K S\n"
  "parameter P ER0 AE1 M AH0 T ER0\n"
  "parameters P ER0 AE1 M AH0 T ER0 Z\n"
  "paramount P EH1 R AH0 M AW2 N T\n"
  "paranoia P EH2 R AH0 N OY1 AH0\n"
  "paranoid P EH1 R AH0 N OY2 D\n"
  "paranormal P EH0 R AH0 N AO1 R M AH0 L\n"
  "parasite P EH1 R AH0 S AY2 T\n"
  "parasites P EH1 R AH0 S AY2 T S\n"
  "parasitic P EH2 R AH0 S IH1 T IH0 K\n"
  "parcel P AA1 R S AH0 L\n"
  "parcels P AA1 R S AH0 L Z\n"
  "parent P EH1 R AH0 N T\n"
  "parental P ER0 EH1 N T AH0 L\n"
  "parenthood P EH1 R AH0 N T HH UH2 D\n"
  "parenting P EH1 R AH0 N T IH0 NG\n"
  "parents P EH1 R AH0 N T S\n"
  "parisian P ER0 IH1 ZH AH0 N\n"
  "parity P EH1 R AH0 T IY0\n"
  "parliament P AA1 R L AH0 M AH0 N T\n"
  "parliamentary P AA2 R L AH0 M EH1 N T ER0 IY0\n"
  "parody P EH1 R AH0 D IY0\n"
  "parole P ER0 OW1 L\n"
  "parrot P EH1 R AH0 T\n"
  "parry P EH1 R IY0\n"
  "parsons P AA1 R S AH0 N Z\n"
  "participant P AA0 R T IH1 S AH0 P AH0 N T\n"
  "participants P AA0 R T IH1 S AH0 P AH0 N T S\n"
  "participate P AA0 R T IH1 S AH0 P EY2 T\n"
  "participated P AA0 R T IH1 S AH0 P EY2 T IH0 D\n"
  "participates P AA0 R T IH1 S AH0 P EY2 T S\n"
  "participating P AA0 R T IH1 S AH0 P EY2 T IH0 NG\n"
  "participation P AA0 R T IH2 S AH0 P EY1 SH AH0 N\n"
  "particular P ER0 T IH1 K Y AH0 L ER0\n"
  "particularly P AA2 R T IH1 K Y AH0 L ER0 L IY0\n"
  "parties P AA1 R T IY0 Z\n"
  "partisan P AA1 R T AH0 Z AH0 N\n"
  "partnered P AA1 R T N ER0 D\n"
  "partnering P AA1 R T N ER0 IH0 NG\n"
  "pas P AA1 Z\n"
  "pasadena P AE2 S AH0 D IY1 N ER0\n"
  "pascal P AE0 S K AE1 L\n"
  "paso P AE1 S OW0\n"
  "passenger P AE1 S AH0 N JH ER0\n"
  "passengers P AE1 S AH0 N JH ER0 Z\n"
  "passionate P AE1 SH AH0 N AH0 T\n"
  "passionately P AE1 SH AH0 N AH0 T L IY0\n"
  "password P AE1 S W ER2 D\n"
  "passwords P AE1 S W ER2 D Z\n"
  "pasta P AA1 S T AH0\n"
  "paste P EY1 S T\n"
  "pastoral P AE1 S T ER0 AH0 L\n"
  "pastry P EY1 S T R IY0\n"
  "patel P AH0 T EH1 L\n"
  "patent P AE1 T AH0 N T\n"
  "patented P AE1 T AH0 N T IH0 D\n"
  "patents P AE1 T AH0 N T S\n"
  "paternal P AH0 T ER1 N AH0 L\n"
  "pathetic P AH0 TH EH1 T IH0 K\n"
  "pathogens P AE1 TH AH0 JH AH0 N Z\n"
  "pathological P AE2 TH AH0 L AA1 JH IH0 K AH0 L\n"
  "pathology P AH0 TH AA1 L AH0 JH IY0\n"
  "pathways P AE1 TH W EY2 Z\n"
  "patio P AE1 T IY0 OW2\n"
  "patriarch P EY1 T R IY0 AA2 R K\n"
  "patricia P AH0 T R IH1 SH AH0\n"
  "patriot P EY1 T R IY0 AH0 T\n"
  "patriotic P EY2 T R IY0 AA1 T IH0 K\n"
  "patriotism P EY1 T R IY0 AH0 T IH2 Z AH0 M\n"
  "patriots P EY1 T R IY0 AH0 T S\n"
  "patrol P AH0 T R OW1 L\n"
  "patrols P AH0 T R OW1 L Z\n"
  "patron P EY1 T R AH0 N\n"
  "patronage P AE1 T R AH0 N IH0 JH\n"
  "patrons P EY1 T R AH0 N Z\n"
  "paula P AO1 L AH0\n"
  "pauline P AO0 L IY1 N\n"
  "pavement P EY1 V M AH0 N T\n"
  "pavilion P AH0 V IH1 L Y AH0 N\n"
  "payment P EY1 M AH0 N T\n"
  "payments P EY1 M AH0 N T S\n"
  "paypal P EY1 P AH2 L\n"
  "payroll P EY1 R OW2 L\n"
  "pays P EY1 Z\n"
  "pc P IY1 S IY1\n"
  "pcs P IY1 S IY1 Z\n"
  "pdf P IY2 D IY2 EH1 F\n"
  "peaceful P IY1 S F AH0 L\n"
  "peacefully P IY1 S F AH0 L IY0\n"
  "pear P EH1 R\n"
  "pearce P IH1 R S\n"
  "pearl P ER1 L\n"
  "pearls P ER1 L Z\n"
  "pearson P IH1 R S AH0 N\n"
  "peasant P EH1 Z AH0 N T\n"
  "peasants P EH1 Z AH0 N T S\n"
  "peculiar P AH0 K Y UW1 L Y ER0\n"
  "pedestal P EH1 D AH0 S T AH0 L\n"
  "pedestrian P AH0 D EH1 S T R IY0 AH0 N\n"
  "pedestrians P AH0 D EH1 S T R IY0 AH0 N Z\n"
  "pediatric P IY2 D IY0 AE1 T R IH0 K\n"
  "pediatrics P IY2 D IY0 AE1 T R IH0 K S\n"
  "pedigree P EH1 D AH0 G R IY0\n"
  "pedophile P EH1 D OW0 F AY0 L\n"
  "pedro P EY1 D R OW0\n"
  "pee P IY1\n"
  "peer P IH1 R\n"
  "peers P IH1 R Z\n"
  "pellets P EH1 L AH0 T S\n"
  "pelosi P EH0 L OW1 S IY0\n"
  "pelvis P EH1 L V AH0 S\n"
  "penal P IY1 N AH0 L\n"
  "penalties P EH1 N AH0 L T IY0 Z\n"
  "penalty P EH1 N AH0 L T IY0\n"
  "pencil P EH1 N S AH0 L\n"
  "pencils P EH1 N S AH0 L Z\n"
  "pendant P EH1 N D AH0 N T\n"
  "pendulum P EH1 N JH AH0 L AH0 M\n"
  "penelope P AH0 N EH1 L AH0 P IY0\n"
  "penetrate P EH1 N AH0 T R EY2 T\n"
  "penetrated P EH1 N AH0 T R EY2 T IH0 D\n"
  "penetrating P EH1 N AH0 T R EY2 T IH0 NG\n"
  "penetration P EH2 N AH0 T R EY1 SH AH0 N\n"
  "penguin P EH1 NG G W AH0 N\n"
  "penguins P EH1 NG G W AH0 N Z\n"
  "peninsula P AH0 N IH1 N S AH0 L AH0\n"
  "penis P IY1 N IH0 S\n"
  "pennies P EH1 N IY0 Z\n"
  "pennsylvania P EH2 N S AH0 L V EY1 N Y AH0\n"
  "pentagon P EH1 N T IH0 G AA2 N\n"
  "penthouse P EH1 N T HH AW2 S\n"
  "pepe P EH1 P IY0\n"
  "pepsi P EH1 P S IY0\n"
  "perceive P ER0 S IY1 V\n"
  "perceived P ER0 S IY1 V D\n"
  "percent P ER0 S EH1 N T\n"
  "percentage P ER0 S EH1 N T AH0 JH\n"
  "percentages P ER0 S EH1 N T IH0 JH IH0 Z\n"
  "perception P ER0 S EH1 P SH AH0 N\n"
  "perceptions P ER0 S EH1 P SH AH0 N Z\n"
  "percussion P ER0 K AH1 SH AH0 N\n"
  "perennial P ER0 EH1 N IY0 AH0 L\n"
  "perfect P ER0 F EH1 K T\n"
  "perfected P ER0 F EH1 K T IH0 D\n"
  "perfection P ER0 F EH1 K SH AH0 N\n"
  "perfectly P ER1 F AH0 K T L IY0\n"
  "perform P ER0 F AO1 R M\n"
  "performance P ER0 F AO1 R M AH0 N S\n"
  "performances P ER0 F AO1 R M AH0 N S AH0 Z\n"
  "performed P ER0 F AO1 R M D\n"
  "performer P ER0 F AO1 R M ER0\n"
  "performers P ER0 F AO1 R M ER0 Z\n"
  "performing P ER0 F AO1 R M IH0 NG\n"
  "performs P ER0 F AO1 R M Z\n"
  "perfume P ER0 F Y UW1 M\n"
  "perhaps P ER0 HH AE1 P S\n"
  "peril P EH1 R AH0 L\n"
  "perimeter P ER0 IH1 M AH0 T ER0\n"
  "period P IH1 R IY0 AH0 D\n"
  "periodic P IH2 R IY0 AA1 D IH0 K\n"
  "periods P IH1 R IY0 AH0 D Z\n"
  "peripheral P ER0 IH1 F ER0 AH0 L\n"
  "periphery P ER0 IH1 F ER0 IY0\n"
  "permanent P ER1 M AH0 N AH0 N T\n"
  "permanently P ER1 M AH0 N AH0 N T L IY0\n"
  "permission P ER0 M IH1 SH AH0 N\n"
  "permitted P ER0 M IH1 T IH0 D\n"
  "permitting P ER0 M IH1 T IH0 NG\n"
  "perpendicular P ER2 P AH0 N D IH1 K Y AH0 L ER0\n"
  "perpetrated P ER1 P AH0 T R EY2 T IH0 D\n"
  "perpetrator P ER1 P AH0 T R EY2 T ER0\n"
  "perpetrators P ER1 P AH0 T R EY2 T ER0 Z\n"
  "perpetual P ER0 P EH1 CH UW0 AH0 L\n"
  "perry P EH1 R IY0\n"
  "persecuted P ER1 S AH0 K Y UW2 T IH0 D\n"
  "persecution P ER2 S AH0 K Y UW1 SH AH0 N\n"
  "perseverance P ER2 S AH0 V IH1 R AH0 N S\n"
  "persia P ER1 ZH AH0\n"
  "persian P ER1 ZH AH0 N\n"
  "persist P ER0 S IH1 S T\n"
  "persisted P ER0 S IH1 S T IH0 D\n"
  "persistence P ER0 S IH1 S T AH0 N S\n"
  "persistent P ER0 S IH1 S T AH0 N T\n"
  "persists P ER0 S IH1 S T S\n"
  "persona P ER0 S OW1 N AH0\n"
  "personal P ER1 S IH0 N AH0 L\n"
  "personalities P ER2 S AH0 N AE1 L IH0 T IY0 Z\n"
  "personality P ER2 S AH0 N AE1 L IH0 T IY0\n"
  "personalized P ER1 S AH0 N AH0 L AY2 Z D\n"
  "personally P ER1 S AH0 N AH0 L IY0\n"
  "personnel P ER2 S AH0 N EH1 L\n"
  "persons P ER1 S AH0 N Z\n"
  "perspective P ER0 S P EH1 K T IH0 V\n"
  "perspectives P ER0 S P EH1 K T IH0 V Z\n"
  "persuade P ER0 S W EY1 D\n"
  "persuaded P ER0 S W EY1 D IH0 D\n"
  "persuasion P ER0 S W EY1 ZH AH0 N\n"
  "persuasive P ER0 S W EY1 S IH0 V\n"
  "pertaining P ER0 T EY1 N IH0 NG\n"
  "pertinent P ER1 T IH0 N IH0 N T\n"
  "peru P ER0 UW1\n"
  "peruvian P ER0 UW1 V IY0 AH0 N\n"
  "pervasive P ER0 V EY1 S IH0 V\n"
  "pessimistic P EH2 S AH0 M IH1 S T IH0 K\n"
  "pesticide P EH1 S T AH0 S AY2 D\n"
  "pesticides P EH1 S T AH0 S AY2 D Z\n"
  "peters P IY1 T ER0 Z\n"
  "petersburg P IY1 T ER0 Z B ER0 G\n"
  "peterson P IY1 T ER0 S AH0 N\n"
  "petit P EH1 T IY0\n"
  "petite P AH0 T IY1 T\n"
  "petition P AH0 T IH1 SH AH0 N\n"
  "petitions P AH0 T IH1 SH AH0 N Z\n"
  "petra P EH1 T R AH0\n"
  "petrol P EH1 T R OW0 L\n"
  "petroleum P AH0 T R OW1 L IY0 AH0 M\n"
  "peyton P EY1 T AH0 N\n"
  "pga P IY1 JH IY1 EY1\n"
  "ph P IY1 EY1 CH\n"
  "pharaoh F EH1 R OW0\n"
  "pharma F AA1 R M AH0\n"
  "pharmaceutical F AA2 R M AH0 S UW1 T IH0 K AH0 L\n"
  "pharmaceuticals F AA2 R M AH0 S UW1 T IH0 K AH0 L Z\n"
  "pharmacist F AA1 R M AH0 S IH0 S T\n"
  "pharmacy F AA1 R M AH0 S IY0\n"
  "phase F EY1 Z\n"
  "phased F EY1 Z D\n"
  "phases F EY1 Z AH0 Z\n"
  "phd P IY1 EY2 CH D IY1\n"
  "phenomena F AH0 N AA1 M AH0 N AH0\n"
  "phenomenal F AH0 N AA1 M AH0 N AH0 L\n"
  "phenomenon F AH0 N AA1 M AH0 N AA2 N\n"
  "phi F AY1\n"
  "philadelphia F IH2 L AH0 D EH1 L F IY0 AH0\n"
  "philanthropy F IH0 L AE1 N TH R AH0 P IY0\n"
  "philip F IH1 L AH0 P\n"
  "philippe F IH0 L IY1 P EY0\n"
  "philippine F IH1 L AH0 P IY2 N\n"
  "philippines F IH1 L AH0 P IY2 N Z\n"
  "philips F IH1 L AH0 P S\n"
  "phillies F IH1 L IY0 Z\n"
  "philosopher F AH0 L AA1 S AH0 F ER0\n"
  "philosophers F AH0 L AA1 S AH0 F ER0 Z\n"
  "philosophical F IH2 L AH0 S AA1 F IH0 K AH0 L\n"
  "philosophy F AH0 L AA1 S AH0 F IY0\n"
  "phoebe F IY1 B IY0\n"
  "phoenix F IY1 N IH0 K S\n"
  "phony F OW1 N IY0\n"
  "phosphorus F AA1 S F ER0 AH0 S\n"
  "photo F OW1 T OW2\n"
  "photograph F OW1 T AH0 G R AE2 F\n"
  "photographed F OW1 T AH0 G R AE2 F T\n"
  "photographer F AH0 T AA1 G R AH0 F ER0\n"
  "photographers F AH0 T AA1 G R AH0 F ER0 Z\n"
  "photographic F OW2 T AH0 G R AE1 F IH0 K\n"
  "photographs F OW1 T AH0 G R AE2 F S\n"
  "photography F AH0 T AA1 G R AH0 F IY0\n"
  "photon F OW1 T AA2 N\n"
  "photos F OW1 T OW2 Z\n"
  "photoshop F OW1 T OW2 SH AA2 P\n"
  "php P IY1 EY1 CH P IY1\n"
  "phrase F R EY1 Z\n"
  "phrases F R EY1 Z AH0 Z\n"
  "phyllis F IH1 L IH0 S\n"
  "physical F IH1 Z IH0 K AH0 L\n"
  "physically F IH1 Z IH0 K AH0 L IY0\n"
  "physician F AH0 Z IH1 SH AH0 N\n"
  "physicians F AH0 Z IH1 SH AH0 N Z\n"
  "physicist F IH1 Z IH0 S IH0 S T\n"
  "physicists F IH1 Z IH0 S IH0 S T S\n"
  "physics F IH1 Z IH0 K S\n"
  "physiological F IH2 Z IY0 AH0 L AA1 JH IH0 K AH0 L\n"
  "physiology F IH2 Z IY0 AA1 L AH0 JH IY0\n"
  "physique F AH0 Z IY1 K\n"
  "pi P AY1\n"
  "pianist P IY0 AE1 N AH0 S T\n"
  "piano P IY0 AE1 N OW0\n"
  "picasso P IH0 K AA1 S OW0\n"
  "picket P IH1 K IH0 T\n"
  "pickup P IH1 K AH2 P\n"
  "picturesque P IH1 K CH ER0 AH0 S K\n"
  "pier P IH1 R\n"
  "pierce P IH1 R S\n"
  "pierced P IH1 R S T\n"
  "piercing P IH1 R S IH0 NG\n"
  "pierre P IY0 EH1 R\n"
  "piers P IH1 R Z\n"
  "pigeon P IH1 JH AH0 N\n"
  "pigeons P IH1 JH AH0 N Z\n"
  "pigment P IH1 G M AH0 N T\n"
  "pilgrimage P IH1 L G R AH0 M AH0 JH\n"
  "pilgrims P IH1 L G R AH0 M Z\n"
  "pillars P IH1 L ER0 Z\n"
  "pilot P AY1 L AH0 T\n"
  "pilots P AY1 L AH0 T S\n"
  "pineapple P AY1 N AE2 P AH0 L\n"
  "pinnacle P IH1 N AH0 K AH0 L\n"
  "pint P AY1 N T\n"
  "pinterest P IH1 N T R AH0 S T\n"
  "pioneer P AY2 AH0 N IH1 R\n"
  "pioneered P AY2 AH0 N IH1 R D\n"
  "pioneering P AY2 AH0 N IH1 R IH0 NG\n"
  "pioneers P AY2 AH0 N IH1 R Z\n"
  "pious P AY1 AH0 S\n"
  "pipeline P AY1 P L AY2 N\n"
  "pipelines P AY1 P L AY2 N Z\n"
  "piracy P AY1 R AH0 S IY0\n"
  "pirate P AY1 R AH0 T\n"
  "pirates P AY1 R AH0 T S\n"
  "pistol P IH1 S T AH0 L\n"
  "pistols P IH1 S T AH0 L Z\n"
  "pistons P IH1 S T AH0 N Z\n"
  "pity P IH1 T IY0\n"
  "pivot P IH1 V AH0 T\n"
  "pivotal P IH1 V AH0 T AH0 L\n"
  "pixel P IH1 K S AH0 L\n"
  "pixels P IH1 K S AH0 L Z\n"
  "pizza P IY1 T S AH0\n"
  "pizzas P IY1 T S AH0 Z\n"
  "pla P L AA1\n"
  "placebo P L AH0 S IY1 B OW0\n"
  "placement P L EY1 S M AH0 N T\n"
  "placements P L EY1 S M AH0 N T S\n"
  "plague P L EY1 G\n"
  "plagued P L EY1 G D\n"
  "plaid P L AE1 D\n"
  "plaintiff P L EY1 N T AH0 F\n"
  "planet P L AE1 N AH0 T\n"
  "planetary P L AE1 N AH0 T EH2 R IY0\n"
  "planets P L AE1 N AH0 T S\n"
  "plaque P L AE1 K\n"
  "plasma P L AE1 Z M AH0\n"
  "plateau P L AE0 T OW1\n"
  "platinum P L AE1 T N AH0 M\n"
  "plato P L EY1 T OW0\n"
  "platoon P L AH0 T UW1 N\n"
  "plausible P L AO1 Z AH0 B AH0 L\n"
  "played P L EY1 D\n"
  "playful P L EY1 F AH0 L\n"
  "plays P L EY1 Z\n"
  "plaza P L AA1 Z AH0\n"
  "pleaded P L IY1 D IH0 D\n"
  "pleasant P L EH1 Z AH0 N T\n"
  "pleasantly P L EH1 Z AH0 N T L IY0\n"
  "please P L IY1 Z\n"
  "plentiful P L EH1 N T AH0 F AH0 L\n"
  "plotted P L AA1 T IH0 D\n"
  "plugin P L AH1 G IH0 N\n"
  "plumber P L AH1 M ER0\n"
  "plumbing P L AH1 M IH0 NG\n"
  "plunge P L AH1 N JH\n"
  "plunged P L AH1 N JH D\n"
  "plurality P L ER0 AE1 L IH0 T IY0\n"
  "pluto P L UW1 T OW0\n"
  "plymouth P L IH1 M AH0 TH\n"
  "pm P IY1 EH1 M\n"
  "pneumonia N UW0 M OW1 N Y AH0\n"
  "pocket P AA1 K AH0 T\n"
  "pockets P AA1 K AH0 T S\n"
  "podcast P AO1 D K AE2 S T\n"
  "podium P OW1 D IY0 AH0 M\n"
  "poem P OW1 AH0 M\n"
  "poems P OW1 AH0 M Z\n"
  "poet P OW1 AH0 T\n"
  "poetry P OW1 AH0 T R IY0\n"
  "poets P OW1 AH0 T S\n"
  "poignant P OY1 N Y AH0 N T\n"
  "point P OY1 N T\n"
  "pointless P OY1 N T L AH0 S\n"
  "poisoned P OY1 Z AH0 N D\n"
  "poisoning P OY1 Z AH0 N IH0 NG\n"
  "pokemon P OW1 K EY0 M AH0 N\n"
  "pol P AO1 L\n"
  "poland P OW1 L AH0 N D\n"
  "polar P OW1 L ER0\n"
  "polarization P OW2 L ER0 AH0 Z EY1 SH AH0 N\n"
  "polarized P OW1 L ER0 AY2 Z D\n"
  "police P AH0 L IY1 S\n"
  "policeman P AH0 L IY1 S M AH0 N\n"
  "policemen P AH0 L IY1 S M IH0 N\n"
  "policies P AA1 L AH0 S IY0 Z\n"
  "policing P AH0 L IY1 S IH0 NG\n"
  "policy P AA1 L AH0 S IY0\n"
  "polio P OW1 L IY0 OW2\n"
  "polite P AH0 L AY1 T\n"
  "politely P AH0 L AY1 T L IY0\n"
  "political P AH0 L IH1 T AH0 K AH0 L\n"
  "politically P AH0 L IH1 T IH0 K AH0 L IY0\n"
  "politician P AA2 L AH0 T IH1 SH AH0 N\n"
  "politicians P AA2 L AH0 T IH1 SH AH0 N Z\n"
  "politics P AA1 L AH0 T IH2 K S\n"
  "poll P OW1 L\n"
  "pollen P AA1 L AH0 N\n"
  "polling P OW1 L IH0 NG\n"
  "polls P OW1 L Z\n"
  "pollutants P AH0 L UW1 T AH0 N T S\n"
  "polluted P AH0 L UW1 T IH0 D\n"
  "pollution P AH0 L UW1 SH AH0 N\n"
  "polo P OW1 L OW0\n"
  "polymer P AA1 L AH0 M ER0\n"
  "pond P AA1 N D\n"
  "ponder P AA1 N D ER0\n"
  "ponds P AA1 N D Z\n"
  "ponies P OW1 N IY0 Z\n"
  "pony P OW1 N IY2\n"
  "poor P UW1 R\n"
  "poorer P UW1 R ER0\n"
  "poorest P UW1 R IH0 S T\n"
  "poorly P UW1 R L IY0\n"
  "populace P AA1 P Y AH0 L AH0 S\n"
  "popular P AA1 P Y AH0 L ER0\n"
  "popularity P AA2 P Y AH0 L EH1 R AH0 T IY0\n"
  "populated P AA1 P Y AH0 L EY2 T IH0 D\n"
  "population P AA2 P Y AH0 L EY1 SH AH0 N\n"
  "populations P AA2 P Y AH0 L EY1 SH AH0 N Z\n"
  "populist P AA1 P Y AH0 L AH0 S T\n"
  "populous P AA1 P Y AH0 L AH0 S\n"
  "porcelain P AO1 R S AH0 L AH0 N\n"
  "pornography P AO0 R N AA1 G R AH0 F IY0\n"
  "porsche P AO1 R SH AH0\n"
  "portfolio P AO0 R T F OW1 L IY0 OW2\n"
  "portfolios P AO0 R T F OW1 L IY0 OW2 Z\n"
  "portland P AO1 R T L AH0 N D\n"
  "porto P AO1 R T OW0\n"
  "portrait P AO1 R T R AH0 T\n"
  "portraits P AO1 R T R AH0 T S\n"
  "portrayed P AO0 R T R EY1 D\n"
  "portrays P AO0 R T R EY1 Z\n"
  "portsmouth P AO1 R T S M AH0 TH\n"
  "portugal P AO1 R CH AH0 G AH0 L\n"
  "portuguese P AO1 R CH AH0 G IY2 Z\n"
  "pos P AA1 S\n"
  "position P AH0 Z IH1 SH AH0 N\n"
  "positioned P AH0 Z IH1 SH AH0 N D\n"
  "positioning P AH0 Z IH1 SH AH0 N IH0 NG\n"
  "positions P AH0 Z IH1 SH AH0 N Z\n"
  "positive P AA1 Z AH0 T IH0 V\n"
  "positively P AA1 Z AH0 T IH0 V L IY0\n"
  "positives P AA1 Z AH0 T IH0 V Z\n"
  "possess P AH0 Z EH1 S\n"
  "possessed P AH0 Z EH1 S T\n"
  "possesses P AH0 Z EH1 S AH0 Z\n"
  "possessing P AH0 Z EH1 S IH0 NG\n"
  "possession P AH0 Z EH1 SH AH0 N\n"
  "possessions P AH0 Z EH1 SH AH0 N Z\n"
  "possibilities P AA2 S AH0 B IH1 L AH0 T IY0 Z\n"
  "possibility P AA2 S AH0 B IH1 L AH0 T IY2\n"
  "possible P AA1 S AH0 B AH0 L\n"
  "possibly P AA1 S AH0 B L IY0\n"
  "postage P OW1 S T AH0 JH\n"
  "postal P OW1 S T AH0 L\n"
  "postcard P OW1 S T K AA2 R D\n"
  "postcards P OW1 S T K AA2 R D Z\n"
  "posted P OW1 S T IH0 D\n"
  "poster P OW1 S T ER0\n"
  "posterior P AO2 S T IH1 R Y ER0\n"
  "posters P OW1 S T ER0 Z\n"
  "posting P OW1 S T IH0 NG\n"
  "postpone P OW0 S T P OW1 N\n"
  "postponed P OW0 S T P OW1 N D\n"
  "posts P OW1 S T S\n"
  "postwar P OW1 S T W AO1 R\n"
  "potassium P AH0 T AE1 S IY0 AH0 M\n"
  "potato P AH0 T EY1 T OW2\n"
  "potatoes P AH0 T EY1 T OW0 Z\n"
  "potency P OW1 T AH0 N S IY0\n"
  "potent P OW1 T AH0 N T\n"
  "potential P AH0 T EH1 N SH AH0 L\n"
  "potentially P AH0 T EH1 N SH AH0 L IY0\n"
  "potomac P AH0 T OW1 M AH0 K\n"
  "poultry P OW1 L T R IY0\n"
  "poverty P AA1 V ER0 T IY0\n"
  "powdered P AW1 D ER0 D\n"
  "powell P AW1 AH0 L\n"
  "power P AW1 ER0\n"
  "powered P AW1 ER0 D\n"
  "powerful P AW1 ER0 F AH0 L\n"
  "powerhouse P AW1 ER0 HH AW2 S\n"
  "powering P AW1 ER0 IH0 NG\n"
  "powerless P AW1 ER0 L AH0 S\n"
  "pr P IY1 AA1 R\n"
  "practicing P R AE1 K T AH0 S IH0 NG\n"
  "practise P R AE1 K T IH0 S\n"
  "practised P R AE1 K T IH0 S T\n"
  "practitioner P R AE0 K T IH1 SH AH0 N ER0\n"
  "pradesh P R AH0 D EH1 SH\n"
  "prague P R AA1 G\n"
  "prayed P R EY1 D\n"
  "preacher P R IY1 CH ER0\n"
  "preachers P R IY1 CH ER0 Z\n"
  "precarious P R IY0 K EH1 R IY0 AH0 S\n"
  "precaution P R IY0 K AO1 SH AH0 N\n"
  "precautions P R IY0 K AO1 SH AH0 N Z\n"
  "preceded P R IH0 S IY1 D IH0 D\n"
  "precedence P R EH1 S AH0 D AH0 N S\n"
  "precedent P R EH1 S IH0 D AH0 N T\n"
  "preceding P R IY0 S IY1 D IH0 NG\n"
  "precinct P R IY1 S IH2 NG K T\n"
  "precious P R EH1 SH AH0 S\n"
  "precipitation P R IH0 S IH2 P IH0 T EY1 SH AH0 N\n"
  "precise P R IH0 S AY1 S\n"
  "precisely P R IH0 S AY1 S L IY0\n"
  "precision P R IY0 S IH1 ZH AH0 N\n"
  "precursor P R IY0 K ER1 S ER0\n"
  "predator P R EH1 D AH0 T ER0\n"
  "predators P R EH1 D AH0 T ER0 Z\n"
  "predatory P R EH1 D AH0 T AO2 R IY0\n"
  "predecessor P R EH1 D AH0 S EH2 S ER0\n"
  "predecessors P R EH1 D AH0 S EH2 S ER0 Z\n"
  "predetermined P R IY2 D IY0 T ER1 M IH0 N D\n"
  "predicament P R IH0 D IH1 K AH0 M AH0 N T\n"
  "predict P R IH0 D IH1 K T\n"
  "predictable P R IH0 D IH1 K T AH0 B AH0 L\n"
  "predicted P R IH0 D IH1 K T IH0 D\n"
  "predicting P R IH0 D IH1 K T IH0 NG\n"
  "prediction P R IY0 D IH1 K SH AH0 N\n"
  "predictions P R IY0 D IH1 K SH AH0 N Z\n"
  "predictive P R IH0 D IH1 K T IH0 V\n"
  "predicts P R IH0 D IH1 K T S\n"
  "predominant P R IH0 D AA1 M AH0 N AH0 N T\n"
  "predominantly P R IH2 D AA1 M AH0 N AH0 N T L IY2\n"
  "preface P R EH1 F AH0 S\n"
  "preferable P R EH1 F ER0 AH0 B AH0 L\n"
  "preferably P R EH1 F ER0 AH0 B L IY0\n"
  "preference P R EH1 F ER0 AH0 N S\n"
  "preferences P R EH1 F ER0 AH0 N S IH0 Z\n"
  "preferred P R AH0 F ER1 D\n"
  "preferring P R IH0 F ER1 IH0 NG\n"
  "prefers P R AH0 F ER1 Z\n"
  "pregnancies P R EH1 G N AH0 N S IY0 Z\n"
  "pregnancy P R EH1 G N AH0 N S IY0\n"
  "pregnant P R EH1 G N AH0 N T\n"
  "prehistoric P R IY2 HH IH0 S T AO1 R IH0 K\n"
  "prejudice P R EH1 JH AH0 D IH0 S\n"
  "preliminary P R IH0 L IH1 M AH0 N EH2 R IY0\n"
  "prelude P R EY1 L UW2 D\n"
  "premature P R IY2 M AH0 CH UH1 R\n"
  "prematurely P R IY2 M AH0 CH UH1 R L IY0\n"
  "premier P R EH0 M IH1 R\n"
  "premiere P R EH0 M IH1 R\n"
  "premiered P R EH0 M IH1 R D\n"
  "premieres P R EH0 M IH1 R Z\n"
  "premiership P R EH0 M IH1 R SH IH2 P\n"
  "premise P R EH1 M IH0 S\n"
  "premises P R EH1 M AH0 S AH0 Z\n"
  "premium P R IY1 M IY0 AH0 M\n"
  "premiums P R IY1 M IY0 AH0 M Z\n"
  "preoccupied P R IY0 AA1 K Y AH0 P AY2 D\n"
  "prepaid P R IY0 P EY1 D\n"
  "preparation P R EH2 P ER0 EY1 SH AH0 N\n"
  "preparations P R EH2 P ER0 EY1 SH AH0 N Z\n"
  "preparatory P R IH0 P EH1 R AH0 T AO2 R IY0\n"
  "prepare P R IY0 P EH1 R\n"
  "prepared P R IY0 P EH1 R D\n"
  "preparedness P R IY0 P EH1 R AH0 D N AH0 S\n"
  "prepares P R IY0 P EH1 R Z\n"
  "preparing P R IY0 P EH1 R IH0 NG\n"
  "presbyterian P R EH2 S B IH0 T IH1 R IY0 AH0 N\n"
  "preschool P R IY0 S K UW1 L\n"
  "prescribe P R AH0 S K R AY1 B\n"
  "prescribed P R IY0 S K R AY1 B D\n"
  "prescription P R AH0 S K R IH1 P SH AH0 N\n"
  "prescriptions P R AH0 S K R IH1 P SH AH0 N Z\n"
  "preseason P R IY2 S IY1 Z AH0 N\n"
  "presence P R EH1 Z AH0 N S\n"
  "present P R EH1 Z AH0 N T\n"
  "presentation P R EH2 Z AH0 N T EY1 SH AH0 N\n"
  "presentations P R EH2 Z AH0 N T EY1 SH AH0 N Z\n"
  "presented P R IY0 Z EH1 N T IH0 D\n"
  "presenter P R EH1 Z AH0 N T ER0\n"
  "presenters P R EH1 Z AH0 N T ER0 Z\n"
  "presenting P R IH0 Z EH1 N T IH0 NG\n"
  "presently P R EH1 Z AH0 N T L IY0\n"
  "presents P R EH1 Z AH0 N T S\n"
  "preservation P R EH2 Z ER0 V EY1 SH AH0 N\n"
  "preserve P R AH0 Z ER1 V\n"
  "preserved P R AH0 Z ER1 V D\n"
  "preserves P R AH0 Z ER1 V Z\n"
  "preserving P R AH0 Z ER1 V IH0 NG\n"
  "presided P R IH0 Z AY1 D IH0 D\n"
  "presidency P R EH1 Z AH0 D AH0 N S IY0\n"
  "president P R EH1 Z AH0 D EH2 N T\n"
  "presidential P R EH2 Z AH0 D EH1 N SH AH0 L\n"
  "presidents P R EH1 Z AH0 D EH2 N T S\n"
  "presiding P R IH0 Z AY1 D IH0 NG\n"
  "pressure P R EH1 SH ER0\n"
  "pressured P R EH1 SH ER0 D\n"
  "pressures P R EH1 SH ER0 Z\n"
  "prestige P R EH0 S T IY1 ZH\n"
  "prestigious P R EH0 S T IH1 JH AH0 S\n"
  "preston P R EH1 S T AH0 N\n"
  "presumably P R AH0 Z UW1 M AH0 B L IY0\n"
  "presume P R IH0 Z UW1 M\n"
  "presumed P R AH0 Z UW1 M D\n"
  "pretend P R IY0 T EH1 N D\n"
  "pretended P R IY0 T EH1 N D IH0 D\n"
  "pretending P R IY0 T EH1 N D IH0 NG\n"
  "pretends P R IY0 T EH1 N D Z\n"
  "pretext P R IY1 T EH2 K S T\n"
  "pretoria P R IY0 T AO1 R IY0 AH0\n"
  "prettier P R IH1 T IY0 ER0\n"
  "prettiest P R IH1 T IY0 AH0 S T\n"
  "pretty P R IH1 T IY0\n"
  "prevail P R IH0 V EY1 L\n"
  "prevailed P R IH0 V EY1 L D\n"
  "prevailing P R IH0 V EY1 L IH0 NG\n"
  "prevalence P R EH1 V AH0 L AH0 N S\n"
  "prevalent P R EH1 V AH0 L AH0 N T\n"
  "prevent P R IH0 V EH1 N T\n"
  "prevented P R IH0 V EH1 N T IH0 D\n"
  "preventing P R IH0 V EH1 N T IH0 NG\n"
  "prevention P R IY0 V EH1 N SH AH0 N\n"
  "preventive P R IH0 V EH1 N T IH0 V\n"
  "prevents P R IH0 V EH1 N T S\n"
  "preview P R IY1 V Y UW2\n"
  "previews P R IY1 V Y UW2 Z\n"
  "previous P R IY1 V IY0 AH0 S\n"
  "previously P R IY1 V IY0 AH0 S L IY0\n"
  "prey P R EY1\n"
  "priceless P R AY1 S L AH0 S\n"
  "priesthood P R IY1 S T HH UH0 D\n"
  "prima P R IY1 M AH0\n"
  "primal P R AY1 M AH0 L\n"
  "primaries P R AY1 M EH2 R IY0 Z\n"
  "primarily P R AY0 M EH1 R AH0 L IY0\n"
  "primary P R AY1 M EH2 R IY0\n"
  "princeton P R IH1 N S T AH0 N\n"
  "principal P R IH1 N S AH0 P AH0 L\n"
  "principally P R IH1 N S IH0 P L IY0\n"
  "principals P R IH1 N S AH0 P AH0 L Z\n"
  "principle P R IH1 N S AH0 P AH0 L\n"
  "principles P R IH1 N S AH0 P AH0 L Z\n"
  "prior P R AY1 ER0\n"
  "priorities P R AY0 AO1 R AH0 T IY0 Z\n"
  "prioritize P R AY0 AO1 R AH0 T AY2 Z\n"
  "priority P R AY0 AO1 R AH0 T IY0\n"
  "prism P R IH1 Z AH0 M\n"
  "prisoner P R IH1 Z AH0 N ER0\n"
  "pristine P R IH1 S T IY0 N\n"
  "privacy P R AY1 V AH0 S IY0\n"
  "private P R AY1 V AH0 T\n"
  "privately P R AY1 V AH0 T L IY0\n"
  "privatization P R AY1 V AH0 T AH0 Z EY1 SH AH0 N\n"
  "privilege P R IH1 V L AH0 JH\n"
  "privileged P R IH1 V L AH0 JH D\n"
  "privileges P R IH1 V L AH0 JH AH0 Z\n"
  "privy P R IH1 V IY0\n"
  "prix P R IY1\n"
  "proactive P R OW2 AE1 K T IH0 V\n"
  "probability P R AA2 B AH0 B IH1 L AH0 T IY2\n"
  "probably P R AA1 B AH0 B L IY2\n"
  "probation P R OW0 B EY1 SH AH0 N\n"
  "problem P R AA1 B L AH0 M\n"
  "problematic P R AA2 B L AH0 M AE1 T IH0 K\n"
  "problems P R AA1 B L AH0 M Z\n"
  "procedural P R AH0 S IY1 JH ER0 AH0 L\n"
  "procedure P R AH0 S IY1 JH ER0\n"
  "procedures P R AH0 S IY1 JH ER0 Z\n"
  "proceed P R AH0 S IY1 D\n"
  "proceeded P R AH0 S IY1 D IH0 D\n"
  "proceeding P R AH0 S IY1 D IH0 NG\n"
  "proceedings P R OW0 S IY1 D IH0 NG Z\n"
  "proceeds P R AH0 S IY1 D Z\n"
  "processes P R AA1 S EH0 S AH0 Z\n"
  "procession P R AH0 S EH1 SH AH0 N\n"
  "proclaim P R OW0 K L EY1 M\n"
  "proclaimed P R OW0 K L EY1 M D\n"
  "proclamation P R AA2 K L AH0 M EY1 SH AH0 N\n"
  "procurement P R OW0 K Y UH1 R M AH0 N T\n"
  "prodigy P R AA1 D AH0 JH IY0\n"
  "produce P R AH0 D UW1 S\n"
  "produced P R AH0 D UW1 S T\n"
  "producer P R AH0 D UW1 S ER0\n"
  "producers P R AH0 D UW1 S ER0 Z\n"
  "produces P R AH0 D UW1 S AH0 Z\n"
  "producing P R AH0 D UW1 S IH0 NG\n"
  "production P R AH0 D AH1 K SH AH0 N\n"
  "productions P R AH0 D AH1 K SH AH0 N Z\n"
  "productive P R AH0 D AH1 K T IH0 V\n"
  "productivity P R OW2 D AH0 K T IH1 V AH0 T IY0\n"
  "profession P R AH0 F EH1 SH AH0 N\n"
  "professional P R AH0 F EH1 SH AH0 N AH0 L\n"
  "professionalism P R AH0 F EH1 SH AH0 N AH0 L IH2 Z AH0 M\n"
  "professionally P R AH0 F EH1 SH AH0 N AH0 L IY0\n"
  "professionals P R AH0 F EH1 SH AH0 N AH0 L Z\n"
  "professions P R AH0 F EH1 SH AH0 N Z\n"
  "professor P R AH0 F EH1 S ER0\n"
  "professors P R AH0 F EH1 S ER0 Z\n"
  "proficiency P R AH0 F IH1 SH AH0 N S IY0\n"
  "proficient P R AA0 F IH1 SH AH0 N T\n"
  "profile P R OW1 F AY2 L\n"
  "profiles P R OW1 F AY2 L Z\n"
  "profiling P R OW1 F AY2 L IH0 NG\n"
  "profitability P R AA2 F IH0 T AH0 B IH1 L IH0 T IY0\n"
  "profitable P R AA1 F AH0 T AH0 B AH0 L\n"
  "profound P R OW0 F AW1 N D\n"
  "profoundly P R OW0 F AW1 N D L IY0\n"
  "prognosis P R AA0 G N OW1 S AH0 S\n"
  "program P R OW1 G R AE2 M\n"
  "programme P R OW1 G R AE2 M\n"
  "programmed P R OW1 G R AE2 M D\n"
  "programmer P R OW1 G R AE2 M ER0\n"
  "programmers P R OW1 G R AE2 M ER0 Z\n"
  "programming P R OW1 G R AE2 M IH0 NG\n"
  "programs P R OW1 G R AE2 M Z\n"
  "progressed P R AH0 G R EH1 S T\n"
  "progresses P R AA1 G R EH2 S AH0 Z\n"
  "progressing P R AH0 G R EH1 S IH0 NG\n"
  "progression P R AH0 G R EH1 SH AH0 N\n"
  "progressive P R AH0 G R EH1 S IH0 V\n"
  "prohibit P R OW0 HH IH1 B AH0 T\n"
  "prohibited P R OW0 HH IH1 B AH0 T AH0 D\n"
  "prohibiting P R OW0 HH IH1 B AH0 T IH0 NG\n"
  "prohibition P R OW2 AH0 B IH1 SH AH0 N\n"
  "prohibits P R OW0 HH IH1 B AH0 T S\n"
  "projected P R AH0 JH EH1 K T AH0 D\n"
  "projectile P R AH0 JH EH1 K T AH0 L\n"
  "projecting P R AH0 JH EH1 K T IH0 NG\n"
  "projection P R AH0 JH EH1 K SH AH0 N\n"
  "projections P R AH0 JH EH1 K SH AH0 N Z\n"
  "projector P R AH0 JH EH1 K T ER0\n"
  "proliferation P R OW2 L IH0 F ER0 EY1 SH AH0 N\n"
  "prolific P R OW0 L IH1 F IH0 K\n"
  "prolonged P R AH0 L AO1 NG D\n"
  "prominence P R AA1 M AH0 N AH0 N S\n"
  "prominent P R AA1 M AH0 N AH0 N T\n"
  "prominently P R AA1 M AH0 N AH0 N T L IY0\n"
  "promise P R AA1 M AH0 S\n"
  "promised P R AA1 M AH0 S T\n"
  "promises P R AA1 M AH0 S AH0 Z\n"
  "promising P R AA1 M AH0 S IH0 NG\n"
  "promo P R OW1 M OW2\n"
  "promote P R AH0 M OW1 T\n"
  "promoted P R AH0 M OW1 T IH0 D\n"
  "promoter P R AH0 M OW1 T ER0\n"
  "promoters P R AH0 M OW1 T ER0 Z\n"
  "promotes P R AH0 M OW1 T S\n"
  "promoting P R AH0 M OW1 T IH0 NG\n"
  "promotion P R AH0 M OW1 SH AH0 N\n"
  "promotional P R AH0 M OW1 SH AH0 N AH0 L\n"
  "promotions P R AH0 M OW1 SH AH0 N Z\n"
  "pronounce P R AH0 N AW1 N S\n"
  "pronounced P R AH0 N AW1 N S T\n"
  "pronouns P R OW1 N AW0 N Z\n"
  "pronunciation P R OW0 N AH2 N S IY0 EY1 SH AH0 N\n"
  "propaganda P R AA2 P AH0 G AE1 N D AH0\n"
  "propagation P R AA2 P AH0 G EY1 SH AH0 N\n"
  "propelled P R AH0 P EH1 L D\n"
  "propeller P R AH0 P EH1 L ER0\n"
  "proper P R AA1 P ER0\n"
  "properties P R AA1 P ER0 T IY0 Z\n"
  "prophecy P R AA1 F AH0 S IY0\n"
  "prophet P R AA1 F AH0 T\n"
  "prophets P R AA1 F AH0 T S\n"
  "proponents P R AH0 P OW1 N AH0 N T S\n"
  "proportion P R AH0 P AO1 R SH AH0 N\n"
  "proportional P R AH0 P AO1 R SH AH0 N AH0 L\n"
  "proportions P R AH0 P AO1 R SH AH0 N Z\n"
  "proposal P R AH0 P OW1 Z AH0 L\n"
  "proposals P R AH0 P OW1 Z AH0 L Z\n"
  "propose P R AH0 P OW1 Z\n"
  "proposed P R AH0 P OW1 Z D\n"
  "proposes P R AH0 P OW1 Z IH0 Z\n"
  "proposing P R AH0 P OW1 Z IH0 NG\n"
  "proposition P R AA2 P AH0 Z IH1 SH AH0 N\n"
  "proprietary P R AH0 P R AY1 AH0 T EH2 R IY0\n"
  "proprietor P R AH0 P R AY1 AH0 T ER0\n"
  "propulsion P R AH0 P AH1 L SH AH0 N\n"
  "pros P R OW1 Z\n"
  "prosecute P R AA1 S AH0 K Y UW2 T\n"
  "prosecuted P R AA1 S IH0 K Y UW2 T IH0 D\n"
  "prosecuting P R AA1 S IH0 K Y UW2 T IH0 NG\n"
  "prosecution P R AA2 S AH0 K Y UW1 SH AH0 N\n"
  "prosecutions P R AA2 S AH0 K Y UW1 SH AH0 N Z\n"
  "prosecutor P R AA1 S IH0 K Y UW2 T ER0\n"
  "prosecutors P R AA1 S IH0 K Y UW2 T ER0 Z\n"
  "prospective P R AH0 S P EH1 K T IH0 V\n"
  "prosperity P R AA0 S P EH1 R AH0 T IY0\n"
  "prostitute P R AA1 S T AH0 T UW2 T\n"
  "prostitutes P R AA1 S T AH0 T UW2 T S\n"
  "prostitution P R AA2 S T AH0 T UW1 SH AH0 N\n"
  "protagonist P R OW0 T AE1 G AH0 N AH0 S T\n"
  "protagonists P R OW0 T AE1 G AH0 N AH0 S T S\n"
  "protect P R AH0 T EH1 K T\n"
  "protected P R AH0 T EH1 K T IH0 D\n"
  "protecting P R AH0 T EH1 K T IH0 NG\n"
  "protection P R AH0 T EH1 K SH AH0 N\n"
  "protections P R AH0 T EH1 K SH AH0 N Z\n"
  "protective P R AH0 T EH1 K T IH0 V\n"
  "protector P R AH0 T EH1 K T ER0\n"
  "protects P R AH0 T EH1 K T S\n"
  "protein P R OW1 T IY2 N\n"
  "proteins P R OW1 T IY2 N Z\n"
  "protest P R OW1 T EH2 S T\n"
  "protestant P R AA1 T AH0 S T AH0 N T\n"
  "protestants P R AA1 T AH0 S T AH0 N T S\n"
  "protested P R AH0 T EH1 S T IH0 D\n"
  "protesters P R OW1 T EH2 S T ER0 Z\n"
  "protesting P R AH0 T EH1 S T IH0 NG\n"
  "protestors P R OW1 T EH2 S T ER0 Z\n"
  "protests P R OW1 T EH2 S T S\n"
  "protocol P R OW1 T AH0 K AA2 L\n"
  "protocols P R OW1 T AH0 K AO2 L Z\n"
  "proton P R OW1 T AA2 N\n"
  "prototype P R OW1 T AH0 T AY2 P\n"
  "prototypes P R OW1 T AH0 T AY2 P S\n"
  "protracted P R OW0 T R AE1 K T IH0 D\n"
  "proudly P R AW1 D L IY0\n"
  "prove P R UW1 V\n"
  "proved P R UW1 V D\n"
  "proven P R UW1 V AH0 N\n"
  "proverbs P R AA1 V ER0 B Z\n"
  "proves P R UW1 V Z\n"
  "provide P R AH0 V AY1 D\n"
  "provided P R AH0 V AY1 D IH0 D\n"
  "providence P R AA1 V AH0 D AH0 N S\n"
  "provider P R AH0 V AY1 D ER0\n"
  "providers P R AH0 V AY1 D ER0 Z\n"
  "provides P R AH0 V AY1 D Z\n"
  "providing P R AH0 V AY1 D IH0 NG\n"
  "province P R AA1 V AH0 N S\n"
  "provinces P R AA1 V AH0 N S AH0 Z\n"
  "provincial P R AH0 V IH1 N SH AH0 L\n"
  "proving P R UW1 V IH0 NG\n"
  "provision P R AH0 V IH1 ZH AH0 N\n"
  "provisional P R AH0 V IH1 ZH AH0 N AH0 L\n"
  "provisions P R AH0 V IH1 ZH AH0 N Z\n"
  "provocative P R OW0 V AA1 K AH0 T IH0 V\n"
  "provoke P R AH0 V OW1 K\n"
  "provoked P R AH0 V OW1 K T\n"
  "provoking P R AH0 V OW1 K IH0 NG\n"
  "prowess P R AW1 AH0 S\n"
  "proximity P R AA0 K S IH1 M AH0 T IY0\n"
  "prudent P R UW1 D AH0 N T\n"
  "prussia P R AH1 SH AH0\n"
  "prussian P R AH1 SH AH0 N\n"
  "psalm S AA1 L M\n"
  "psalms S AA1 L M Z\n"
  "pseudo S UW1 D OW0\n"
  "psi S AY1\n"
  "psych S AY1 K\n"
  "psyche S AY1 K IY0\n"
  "psychedelic S AY2 K AH0 D EH1 L IH0 K\n"
  "psychiatric S AY2 K IY0 AE1 T R IH0 K\n"
  "psychiatrist S AH0 K AY1 AH0 T R AH0 S T\n"
  "psychiatrists S AH0 K AY1 AH0 T R AH0 S T S\n"
  "psychiatry S AY0 K AY1 AH0 T R IY0\n"
  "psychic S AY1 K IH0 K\n"
  "psycho S AY1 K OW0\n"
  "psychological S AY2 K AH0 L AA1 JH IH0 K AH0 L\n"
  "psychologically S AY2 K AH0 L AA1 JH IH0 K L IY0\n"
  "psychologist S AY0 K AA1 L AH0 JH AH0 S T\n"
  "psychologists S AY0 K AA1 L AH0 JH AH0 S T S\n"
  "psychology S AY0 K AA1 L AH0 JH IY0\n"
  "psychopath S AY1 K OW0 P AE2 TH\n"
  "psychotherapy S AY2 K OW0 TH EH1 R AH0 P IY0\n"
  "psychotic S AY2 K AA1 T IH0 K\n"
  "ptsd P IY2 T IY1 EH2 S D IY1\n"
  "pu P UW1\n"
  "publication P AH2 B L IH0 K EY1 SH AH0 N\n"
  "pudding P UH1 D IH0 NG\n"
  "puerto P W EH1 R T OW2\n"
  "pulitzer P UH1 L AH0 T S ER0\n"
  "pull P UH1 L\n"
  "pulled P UH1 L D\n"
  "pulling P UH1 L IH0 NG\n"
  "pulls P UH1 L Z\n"
  "pulmonary P UH1 L M AH0 N EH2 R IY0\n"
  "punctuation P AH2 NG K CH UW0 EY1 SH AH0 N\n"
  "punish P AH1 N IH0 SH\n"
  "punishable P AH1 N IH0 SH AH0 B AH0 L\n"
  "punished P AH1 N IH0 SH T\n"
  "punishing P AH1 N IH0 SH IH0 NG\n"
  "punishment P AH1 N IH0 SH M AH0 N T\n"
  "punishments P AH1 N IH0 SH M AH0 N T S\n"
  "punitive P Y UW1 N AH0 T IH0 V\n"
  "pupil P Y UW1 P AH0 L\n"
  "pupils P Y UW1 P AH0 L Z\n"
  "puppet P AH1 P AH0 T\n"
  "puppets P AH1 P AH0 T S\n"
  "puppies P AH1 P IY0 Z\n"
  "purchase P ER1 CH AH0 S\n"
  "purchased P ER1 CH AH0 S T\n"
  "purchaser P ER1 CH AH0 S ER0\n"
  "purchases P ER1 CH AH0 S AH0 Z\n"
  "purchasing P ER1 CH AH0 S IH0 NG\n"
  "purdue P ER0 D UW1\n"
  "purification P Y UH2 R AH0 F AH0 K EY1 SH AH0 N\n"
  "purported P ER0 P AO1 R T IH0 D\n"
  "purpose P ER1 P AH0 S\n"
  "purposely P ER1 P AH0 S L IY0\n"
  "purposes P ER1 P AH0 S AH0 Z\n"
  "pursuant P ER0 S UW1 AH0 N T\n"
  "pursue P ER0 S UW1\n"
  "pursued P ER0 S UW1 D\n"
  "pursuing P ER0 S UW1 IH0 NG\n"
  "pursuit P ER0 S UW1 T\n"
  "pursuits P ER0 S UW1 T S\n"
  "push P UH1 SH\n"
  "pushed P UH1 SH T\n"
  "pushes P UH1 SH AH0 Z\n"
  "pushing P UH1 SH IH0 NG\n"
  "pussy P UH1 S IY0\n"
  "putin P UW1 T IH0 N\n"
  "putnam P AH1 T N AH0 M\n"
  "puts P UH1 T S\n"
  "pyramid P IH1 R AH0 M IH0 D\n"
  "pyramids P IH1 R AH0 M IH0 D Z\n"
  "python P AY1 TH AA0 N\n"
  "q K Y UW1\n"
  "qaeda K AY1 D AA0\n"
  "qatar K AH2 T AA1 R\n"
  "qi K IY1\n"
  "qu K UW1\n"
  "quad K W AA1 D\n"
  "quadrant K W AA1 D R AH0 N T\n"
  "qualification K W AA2 L AH0 F AH0 K EY1 SH AH0 N\n"
  "qualifications K W AA2 L AH0 F AH0 K EY1 SH AH0 N Z\n"
  "qualified K W AA1 L AH0 F AY2 D\n"
  "qualifier K W AA1 L AH0 F AY2 ER0\n"
  "qualifiers K W AA1 L AH0 F AY2 ER0 Z\n"
  "qualifies K W AA1 L AH0 F AY2 Z\n"
  "qualify K W AA1 L AH0 F AY2\n"
  "qualifying K W AA1 L AH0 F AY2 IH0 NG\n"
  "qualitative K W AA1 L AH0 T EY2 T IH0 V\n"
  "qualities K W AA1 L AH0 T IY0 Z\n"
  "quality K W AA1 L AH0 T IY0\n"
  "quantitative K W AA1 N T IH0 T EY2 T IH0 V\n"
  "quantities K W AA1 N T AH0 T IY0 Z\n"
  "quantity K W AA1 N T AH0 T IY0\n"
  "quantum K W AA1 N T AH0 M\n"
  "quarantine K W AO1 R AH0 N T IY2 N\n"
  "quarrel K W AO1 R AH0 L\n"
  "quartz K W AO1 R T S\n"
  "quasi K W AA1 S IY0\n"
  "quay K IY1\n"
  "que K Y UW1\n"
  "quebec K W AH0 B EH1 K\n"
  "queensland K W IY1 N Z L AE2 N D\n"
  "queer K W IH1 R\n"
  "queries K W IH1 R IY0 Z\n"
  "query K W IY1 R IY0\n"
  "questioned K W EH1 S CH AH0 N D\n"
  "questioning K W EH1 S CH AH0 N IH0 NG\n"
  "queue K Y UW1\n"
  "qui K IY1\n"
  "quickest K W IH1 K IH0 S T\n"
  "quiet K W AY1 AH0 T\n"
  "quieter K W AY1 AH0 T ER0\n"
  "quietly K W AY1 AH0 T L IY0\n"
  "quota K W OW1 T AH0\n"
  "quotas K W OW1 T AH0 Z\n"
  "quotation K W OW0 T EY1 SH AH0 N\n"
  "quotations K W OW0 T EY1 SH AH0 N Z\n"
  "r AA1 R\n"
  "ra R AA1\n"
  "rabbi R AE1 B AY2\n"
  "rabbits R AE1 B AH0 T S\n"
  "raccoon R AE0 K UW1 N\n"
  "rachel R EY1 CH AH0 L\n"
  "racism R EY1 S IH2 Z AH0 M\n"
  "racist R EY1 S IH0 S T\n"
  "racists R EY1 S IH0 S T S\n"
  "racket R AE1 K IH0 T\n"
  "radar R EY1 D AA2 R\n"
  "radial R EY1 D IY0 AH0 L\n"
  "radiant R EY1 D IY2 AH0 N T\n"
  "radiation R EY2 D IY0 EY1 SH AH0 N\n"
  "radiator R EY1 D IY0 EY2 T ER0\n"
  "radically R AE1 D IH0 K L IY0\n"
  "radio R EY1 D IY0 OW2\n"
  "radioactive R EY2 D IY0 OW0 AE1 K T IH0 V\n"
  "radios R EY1 D IY0 OW2 Z\n"
  "radius R EY1 D IY0 AH0 S\n"
  "rae R EY1\n"
  "rafael R AA2 F AY0 EH1 L\n"
  "rahman R AA1 M AH0 N\n"
  "rahul R AH0 HH UW1 L\n"
  "rai R AA1 IY0\n"
  "railways R EY1 L W EY2 Z\n"
  "rainforest R AY1 N F AO2 R AH0 S T\n"
  "raj R AA1 ZH\n"
  "raleigh R AO1 L IY0\n"
  "rallied R AE1 L IY0 D\n"
  "rallies R AE1 L IY0 Z\n"
  "rally R AE1 L IY0\n"
  "ralph R AE1 L F\n"
  "rama R AA1 M AH0\n"
  "ramifications R AE2 M AH0 F AH0 K EY1 SH AH0 N Z\n"
  "ramirez R AH0 M IH1 R EH0 Z\n"
  "ramon R AH0 M OW1 N\n"
  "ramos R AA1 M OW0 S\n"
  "rampage R AE1 M P EY2 JH\n"
  "rampant R AE1 M P AH0 N T\n"
  "ramsey R AE1 M Z IY0\n"
  "randall R AE1 N D AH0 L\n"
  "rao R AW1\n"
  "raphael R AA2 F AY0 EH1 L\n"
  "rapidly R AE1 P AH0 D L IY0\n"
  "rapist R EY1 P IH0 S T\n"
  "rapists R EY1 P IH0 S T S\n"
  "raspberry R AE1 Z B EH2 R IY0\n"
  "ratified R AE1 T AH0 F AY2 D\n"
  "ratings R EY1 T IH0 NG Z\n"
  "ratio R EY1 SH IY0 OW2\n"
  "rational R AE1 SH AH0 N AH0 L\n"
  "rationale R AE2 SH AH0 N AE1 L\n"
  "ratios R EY1 SH IY0 OW2 Z\n"
  "raven R EY1 V AH0 N\n"
  "ravens R EY1 V AH0 N Z\n"
  "ravi R AA2 V IY1\n"
  "raw R AA1\n"
  "raymond R EY1 M AH0 N D\n"
  "rays R EY1 Z\n"
  "razor R EY1 Z ER0\n"
  "rea R EY1\n"
  "react R IY0 AE1 K T\n"
  "reacted R IY0 AE1 K T IH0 D\n"
  "reacting R IY0 AE1 K T IH0 NG\n"
  "reaction R IY0 AE1 K SH AH0 N\n"
  "reactions R IY0 AE1 K SH AH0 N Z\n"
  "reactive R IY0 AE1 K T IH0 V\n"
  "reactor R IY0 AE1 K T ER0\n"
  "reactors R IY0 AE1 K T ER0 Z\n"
  "reacts R IY0 AE1 K T S\n"
  "readable R IY1 D AH0 B AH0 L\n"
  "reader R IY1 D ER0\n"
  "readers R IY1 D ER0 Z\n"
  "readily R EH1 D AH0 L IY0\n"
  "readiness R EH1 D IY0 N AH0 S\n"
  "readings R IY1 D IH0 NG Z\n"
  "reads R IY1 D Z\n"
  "reagan R EY1 G AH0 N\n"
  "realise R IY1 AH0 L AY2 Z\n"
  "realised R IY1 AH0 L AY2 Z D\n"
  "realism R IY1 AH0 L IH0 Z AH0 M\n"
  "realist R IY1 AH0 L IH0 S T\n"
  "realistic R IY2 AH0 L IH1 S T IH0 K\n"
  "realistically R IY2 AH0 L IH1 S T IH0 K L IY0\n"
  "realities R IY2 AE1 L AH0 T IY2 Z\n"
  "reality R IY2 AE1 L AH0 T IY2\n"
  "realization R IY1 L AH0 Z EY1 SH AH0 N\n"
  "realize R IY1 AH0 L AY2 Z\n"
  "realized R IY1 AH0 L AY2 Z D\n"
  "realizes R IY1 AH0 L AY2 Z IH0 Z\n"
  "realizing R IY1 AH0 L AY2 Z IH0 NG\n"
  "realm R EH1 L M\n"
  "realms R EH1 L M Z\n"
  "realtor R IY1 AH0 L T ER0\n"
  "reaper R IY1 P ER0\n"
  "rear R IH1 R\n"
  "reason R IY1 Z AH0 N\n"
  "reasonable R IY1 Z AH0 N AH0 B AH0 L\n"
  "reasonably R IY1 Z AH0 N AH0 B L IY0\n"
  "reasoned R IY1 Z AH0 N D\n"
  "reasoning R IY1 Z AH0 N IH0 NG\n"
  "reasons R IY1 Z AH0 N Z\n"
  "reassurance R IY2 AH0 SH UH1 R AH0 N S\n"
  "reassure R IY2 AH0 SH UH1 R\n"
  "reassuring R IY2 AH0 SH UH1 R IH0 NG\n"
  "rebecca R AH0 B EH1 K AH0\n"
  "rebel R EH1 B AH0 L\n"
  "rebellion R IH0 B EH1 L Y AH0 N\n"
  "rebellious R IH0 B EH1 L Y AH0 S\n"
  "rebels R EH1 B AH0 L Z\n"
  "recalled R IH0 K AO1 L D\n"
  "recalling R IH0 K AO1 L IH0 NG\n"
  "receipt R IH0 S IY1 T\n"
  "receipts R IH0 S IY1 T S\n"
  "receive R AH0 S IY1 V\n"
  "receiving R AH0 S IY1 V IH0 NG\n"
  "recent R IY1 S AH0 N T\n"
  "recently R IY1 S AH0 N T L IY0\n"
  "receptors R AH0 S EH1 P T ER0 Z\n"
  "recharge R IY0 CH AA1 R JH\n"
  "recipe R EH1 S AH0 P IY0\n"
  "recipes R EH1 S AH0 P IY0 Z\n"
  "recipient R AH0 S IH1 P IY0 AH0 N T\n"
  "recipients R IH0 S IH1 P IY0 AH0 N T S\n"
  "recital R AH0 S AY1 T AH0 L\n"
  "recite R AH0 S AY1 T\n"
  "reckless R EH1 K L AH0 S\n"
  "reckon R EH1 K AH0 N\n"
  "reckoned R EH1 K AH0 N D\n"
  "reckoning R EH1 K AH0 N IH0 NG\n"
  "reclaim R IY0 K L EY1 M\n"
  "reclaimed R IY0 K L EY1 M D\n"
  "recognise R EH1 K AH0 G N AY2 Z\n"
  "recognised R EH1 K AH0 G N AY2 Z D\n"
  "recognition R EH2 K AH0 G N IH1 SH AH0 N\n"
  "recognizable R EH2 K AH0 G N AY1 Z AH0 B AH0 L\n"
  "recognize R EH1 K AH0 G N AY2 Z\n"
  "recognized R EH1 K AH0 G N AY2 Z D\n"
  "recognizes R EH1 K AH0 G N AY2 Z AH0 Z\n"
  "recognizing R EH1 K AH0 G N AY2 Z IH0 NG\n"
  "recollection R EH2 K AH0 L EH1 K SH AH0 N\n"
  "recommend R EH2 K AH0 M EH1 N D\n"
  "recommendation R EH2 K AH0 M AH0 N D EY1 SH AH0 N\n"
  "recommendations R EH2 K AH0 M AH0 N D EY1 SH AH0 N Z\n"
  "recommended R EH2 K AH0 M EH1 N D IH0 D\n"
  "recommending R EH2 K AH0 M EH1 N D IH0 NG\n"
  "recommends R EH2 K AH0 M EH1 N D Z\n"
  "reconcile R EH1 K AH0 N S AY2 L\n"
  "reconciliation R EH2 K AH0 N S IH2 L IY0 EY1 SH AH0 N\n"
  "reconnaissance R IY0 K AA1 N AH0 S AH0 N S\n"
  "reconsider R IY2 K AH0 N S IH1 D ER0\n"
  "reconstructed R IY2 K AH0 N S T R AH1 K T IH0 D\n"
  "reconstruction R IY2 K AH0 N S T R AH1 K SH AH0 N\n"
  "record R AH0 K AO1 R D\n"
  "recorded R AH0 K AO1 R D IH0 D\n"
  "recording R AH0 K AO1 R D IH0 NG\n"
  "recordings R IH0 K AO1 R D IH0 NG Z\n"
  "records R AH0 K AO1 R D Z\n"
  "recover R IH0 K AH1 V ER0\n"
  "recovered R AH0 K AH1 V ER0 D\n"
  "recovering R AH0 K AH1 V ER0 IH0 NG\n"
  "recovers R IH0 K AH1 V ER0 Z\n"
  "recovery R IH0 K AH1 V R IY0\n"
  "recreate R EH1 K R IY0 EY2 T\n"
  "recreation R EH2 K R IY0 EY1 SH AH0 N\n"
  "recreational R EH2 K R IY0 EY1 SH AH0 N AH0 L\n"
  "recruit R AH0 K R UW1 T\n"
  "recruited R IH0 K R UW1 T IH0 D\n"
  "recruiter R IH0 K R UW1 T ER0\n"
  "recruiting R AH0 K R UW1 T IH0 NG\n"
  "recruitment R AH0 K R UW1 T M AH0 N T\n"
  "recruits R AH0 K R UW1 T S\n"
  "rectangular R EH0 K T AE1 NG G Y AH0 L ER0\n"
  "rector R EH1 K T ER0\n"
  "recycle R IY0 S AY1 K AH0 L\n"
  "recycled R IY0 S AY1 K AH0 L D\n"
  "recycling R IY0 S AY1 K AH0 L IH0 NG\n"
  "redeem R IH0 D IY1 M\n"
  "redeemed R IH0 D IY1 M D\n"
  "redemption R IH0 D EH1 M P SH AH0 N\n"
  "redesign R IY2 D IH0 Z AY1 N\n"
  "redesigned R IY2 D IH0 Z AY1 N D\n"
  "redevelopment R IY2 D IH0 V EH1 L AH0 P M AH0 N T\n"
  "redistribution R IY2 D IH0 S T R AH0 B Y UW1 SH AH0 N\n"
  "reduction R AH0 D AH1 K SH AH0 N\n"
  "redundancy R IH0 D AH1 N D AH0 N S IY0\n"
  "redundant R IH0 D AH1 N D AH0 N T\n"
  "reelection R IY0 IH0 L EH1 K SH AH0 N\n"
  "reese R IY1 S\n"
  "refer R AH0 F ER1\n"
  "referee R EH2 F ER0 IY1\n"
  "referees R EH2 F ER0 IY1 Z\n"
  "reference R EH1 F ER0 AH0 N S\n"
  "referenced R EH1 F ER0 AH0 N S T\n"
  "references R EH1 F ER0 AH0 N S IH0 Z\n"
  "referencing R EH1 F ER0 AH0 N S IH0 NG\n"
  "referendum R EH2 F ER0 EH1 N D AH0 M\n"
  "referral R IH0 F ER1 AH0 L\n"
  "referred R AH0 F ER1 D\n"
  "referring R IH0 F ER1 IH0 NG\n"
  "refers R AH0 F ER1 Z\n"
  "refine R AH0 F AY1 N\n"
  "refined R AH0 F AY1 N D\n"
  "refinery R IH0 F AY1 N ER0 IY0\n"
  "refining R AH0 F AY1 N IH0 NG\n"
  "reflect R IH0 F L EH1 K T\n"
  "reflected R IH0 F L EH1 K T IH0 D\n"
  "reflecting R IH0 F L EH1 K T IH0 NG\n"
  "reflection R IH0 F L EH1 K SH AH0 N\n"
  "reflections R IH0 F L EH1 K SH AH0 N Z\n"
  "reflective R IH0 F L EH1 K T IH0 V\n"
  "reflects R IH0 F L EH1 K T S\n"
  "reflex R IY1 F L EH0 K S\n"
  "reform R AH0 F AO1 R M\n"
  "reformation R EH2 F ER0 M EY1 SH AH0 N\n"
  "reformed R IH0 F AO1 R M D\n"
  "reforming R IH0 F AO1 R M IH0 NG\n"
  "reforms R AH0 F AO1 R M Z\n"
  "refrain R IH0 F R EY1 N\n"
  "refresh R IH0 F R EH1 SH\n"
  "refreshed R IY0 F R EH1 SH T\n"
  "refreshing R IH0 F R EH1 SH IH0 NG\n"
  "refrigerator R AH0 F R IH1 JH ER0 EY2 T ER0\n"
  "refuge R EH1 F Y UW0 JH\n"
  "refugee R EH1 F Y UW0 JH IY0\n"
  "refugees R EH1 F Y UW2 JH IY0 Z\n"
  "refusal R AH0 F Y UW1 Z AH0 L\n"
  "refuse R AH0 F Y UW1 Z\n"
  "refused R AH0 F Y UW1 Z D\n"
  "refuses R AH0 F Y UW1 Z AH0 Z\n"
  "refusing R AH0 F Y UW1 Z IH0 NG\n"
  "regain R IH0 G EY1 N\n"
  "regal R IY1 G AH0 L\n"
  "regard R IH0 G AA1 R D\n"
  "regarded R IH0 G AA1 R D IH0 D\n"
  "regarding R IH0 G AA1 R D IH0 NG\n"
  "regardless R AH0 G AA1 R D L AH0 S\n"
  "regards R IH0 G AA1 R D Z\n"
  "regency R IY1 JH AH0 N S IY0\n"
  "regeneration R IY0 JH EH1 N ER0 EY1 SH AH0 N\n"
  "regent R IY1 JH AH0 N T\n"
  "regents R IY1 JH AH0 N T S\n"
  "reggae R EH1 G EY2\n"
  "reggie R EH1 JH IY0\n"
  "regime R AH0 ZH IY1 M\n"
  "regimen R EH1 JH AH0 M AH0 N\n"
  "regiment R EH1 JH AH0 M AH0 N T\n"
  "regiments R EH1 JH AH0 M AH0 N T S\n"
  "regimes R AH0 ZH IY1 M Z\n"
  "regina R IH0 JH IY1 N AH0\n"
  "region R IY1 JH AH0 N\n"
  "regional R IY1 JH AH0 N AH0 L\n"
  "regions R IY1 JH AH0 N Z\n"
  "register R EH1 JH IH0 S T ER0\n"
  "registered R EH1 JH IH0 S T ER0 D\n"
  "registering R EH1 JH IH0 S T ER0 IH0 NG\n"
  "registers R EH1 JH AH0 S T ER0 Z\n"
  "registrar R EH1 JH IH0 S T R AA2 R\n"
  "registration R EH2 JH IH0 S T R EY1 SH AH0 N\n"
  "registry R EH1 JH IH0 S T R IY0\n"
  "regression R AH0 G R EH1 SH AH0 N\n"
  "regret R AH0 G R EH1 T\n"
  "regrets R IH0 G R EH1 T S\n"
  "regretted R IH0 G R EH1 T IH0 D\n"
  "regular R EH1 G Y AH0 L ER0\n"
  "regularly R EH1 G Y AH0 L ER0 L IY0\n"
  "regulars R EH1 G Y AH0 L ER0 Z\n"
  "regulate R EH1 G Y AH0 L EY2 T\n"
  "regulated R EH1 G Y AH0 L EY2 T IH0 D\n"
  "regulates R EH1 G Y AH0 L EY2 T S\n"
  "regulating R EH1 G Y AH0 L EY2 T IH0 NG\n"
  "regulation R EH2 G Y AH0 L EY1 SH AH0 N\n"
  "regulations R EH2 G Y AH0 L EY1 SH AH0 N Z\n"
  "regulator R EH1 G Y AH0 L EY2 T ER0\n"
  "regulators R EH1 G Y AH0 L EY2 T ER0 Z\n"
  "regulatory R EH1 G Y AH0 L AH0 T AO2 R IY0\n"
  "rehabilitation R IY2 HH AH0 B IH2 L AH0 T EY1 SH AH0 N\n"
  "rehearsal R IH0 HH ER1 S AH0 L\n"
  "rehearsals R IH0 HH ER1 S AH0 L Z\n"
  "reich R AY1 K\n"
  "reign R EY1 N\n"
  "reigning R EY1 N IH0 NG\n"
  "reigns R EY1 N Z\n"
  "reilly R AY1 L IY0\n"
  "reimbursement R IY2 IH0 M B ER1 S M AH0 N T\n"
  "rein R EY1 N\n"
  "reindeer R EY1 N D IH2 R\n"
  "reinforce R IY2 IH0 N F AO1 R S\n"
  "reinforced R IY2 IH0 N F AO1 R S T\n"
  "reinforcement R IY2 IH0 N F AO1 R S M AH0 N T\n"
  "reinforcements R IY2 IH0 N F AO1 R S M AH0 N T S\n"
  "reinforcing R IY2 IH0 N F AO1 R S IH0 NG\n"
  "reins R EY1 N Z\n"
  "reinstated R IY2 IH0 N S T EY1 T IH0 D\n"
  "reiterated R IY0 IH1 T ER0 EY2 T IH0 D\n"
  "rejoice R IH0 JH OY1 S\n"
  "relative R EH1 L AH0 T IH0 V\n"
  "relatively R EH1 L AH0 T IH0 V L IY0\n"
  "relatives R EH1 L AH0 T IH0 V Z\n"
  "relativity R EH2 L AH0 T IH1 V AH0 T IY0\n"
  "relaxed R IH0 L AE1 K S T\n"
  "relaxing R IH0 L AE1 K S IH0 NG\n"
  "release R IY0 L IY1 S\n"
  "released R IY0 L IY1 S T\n"
  "releases R IH0 L IY1 S IH0 Z\n"
  "releasing R IY0 L IY1 S IH0 NG\n"
  "relegated R EH1 L AH0 G EY2 T IH0 D\n"
  "relentless R IH0 L EH1 N T L IH0 S\n"
  "relevance R EH1 L AH0 V AH0 N S\n"
  "relevant R EH1 L AH0 V AH0 N T\n"
  "reliability R IY0 L AY2 AH0 B IH1 L AH0 T IY0\n"
  "reliable R IH0 L AY1 AH0 B AH0 L\n"
  "reliably R IH0 L AY1 AH0 B L IY0\n"
  "reliance R IH0 L AY1 AH0 N S\n"
  "reliant R IH0 L AY1 AH0 N T\n"
  "relic R EH1 L IH0 K\n"
  "relics R EH1 L IH0 K S\n"
  "relies R IH0 L AY1 Z\n"
  "religion R IH0 L IH1 JH AH0 N\n"
  "religions R IY0 L IH1 JH AH0 N Z\n"
  "religious R IH0 L IH1 JH AH0 S\n"
  "relish R EH1 L IH0 SH\n"
  "reluctance R IH0 L AH1 K T AH0 N S\n"
  "reluctant R IH0 L AH1 K T AH0 N T\n"
  "reluctantly R IH0 L AH1 K T AH0 N T L IY0\n"
  "rely R IH0 L AY1\n"
  "relying R IY0 L AY1 IH0 NG\n"
  "remarkably R IH0 M AA1 R K AH0 B L IY0\n"
  "remedies R EH1 M AH0 D IY0 Z\n"
  "remedy R EH1 M AH0 D IY0\n"
  "remembered R IH0 M EH1 M B ER0 D\n"
  "remembering R IH0 M EH1 M B ER0 IH0 NG\n"
  "remembrance R IY0 M EH1 M B R AH0 N S\n"
  "reminiscent R EH2 M AH0 N IH1 S AH0 N T\n"
  "remnant R EH1 M N AH0 N T\n"
  "remnants R EH1 M N AH0 N T S\n"
  "remorse R IH0 M AO1 R S\n"
  "removable R IH0 M UW1 V AH0 B AH0 L\n"
  "removal R IH0 M UW1 V AH0 L\n"
  "remuneration R IH0 M Y UW2 N ER0 EY1 SH AH0 N\n"
  "renaissance R EH2 N AH0 S AA1 N S\n"
  "renal R IY1 N AH0 L\n"
  "renault R AH0 N OW1\n"
  "render R EH1 N D ER0\n"
  "rendered R EH1 N D ER0 D\n"
  "rendering R EH1 N D ER0 IH0 NG\n"
  "renders R EH1 N D ER0 Z\n"
  "rendezvous R AA1 N D IH0 V UW2\n"
  "rene R AH0 N EY1\n"
  "renee R AH0 N EY1\n"
  "renew R IH0 N UW1\n"
  "renewable R IY0 N UW1 AH0 B AH0 L\n"
  "renewal R IH0 N UW1 AH0 L\n"
  "renewed R IH0 N UW1 D\n"
  "renovated R EH1 N AH0 V EY2 T IH0 D\n"
  "renovation R EH2 N AH0 V EY1 SH AH0 N\n"
  "renovations R EH1 N AH0 V EY2 SH AH0 N Z\n"
  "renowned R IH0 N AW1 N D\n"
  "rental R EH1 N T AH0 L\n"
  "rentals R EH1 N T AH0 L Z\n"
  "reopen R IY0 OW1 P AH0 N\n"
  "reopened R IY0 OW1 P AH0 N D\n"
  "reorganization R IY2 AO0 R G AH0 N AH0 Z EY1 SH AH0 N\n"
  "repair R IH0 P EH1 R\n"
  "repayment R IY0 P EY1 M AH0 N T\n"
  "repeat R IH0 P IY1 T\n"
  "repeatedly R IH0 P IY1 T IH0 D L IY0\n"
  "repeater R IH0 P IY1 T ER0\n"
  "repent R IH0 P EH1 N T\n"
  "repercussions R IY2 P ER0 K AH1 SH AH0 N Z\n"
  "repertoire R EH1 P ER0 T W AA2 R\n"
  "repetition R EH2 P AH0 T IH1 SH AH0 N\n"
  "repetitive R IH0 P EH1 T IH0 T IH0 V\n"
  "replace R IY2 P L EY1 S\n"
  "replaced R IY2 P L EY1 S T\n"
  "replacement R IH0 P L EY1 S M AH0 N T\n"
  "replacements R IY0 P L EY1 S M AH0 N T S\n"
  "replaces R IH0 P L EY1 S IH0 Z\n"
  "replacing R IH0 P L EY1 S IH0 NG\n"
  "replay R IY0 P L EY1\n"
  "replica R EH1 P L IH0 K AH0\n"
  "replicate R EH1 P L AH0 K EY2 T\n"
  "replication R EH2 P L AH0 K EY1 SH AH0 N\n"
  "replied R IH0 P L AY1 D\n"
  "replies R IH0 P L AY1 Z\n"
  "reply R IH0 P L AY1\n"
  "replying R IH0 P L AY1 IH0 NG\n"
  "reportedly R IH0 P AO1 R T AH0 D L IY0\n"
  "reporter R IH0 P AO1 R T ER0\n"
  "reporters R IH0 P AO1 R T ER0 Z\n"
  "repository R IY0 P AA1 Z AH0 T AO2 R IY0\n"
  "represent R EH2 P R IH0 Z EH1 N T\n"
  "representation R EH2 P R AH0 Z EH0 N T EY1 SH AH0 N\n"
  "representations R EH2 P R AH0 Z AH0 N T EY1 SH AH0 N Z\n"
  "representative R EH2 P R AH0 Z EH1 N T AH0 T IH0 V\n"
  "representatives R EH2 P R AH0 Z EH1 N T AH0 T IH0 V Z\n"
  "represented R EH2 P R IH0 Z EH1 N T IH0 D\n"
  "representing R EH2 P R IH0 Z EH1 N T IH0 NG\n"
  "represents R EH2 P R IH0 Z EH1 N T S\n"
  "repressed R IY0 P R EH1 S T\n"
  "repression R IY0 P R EH1 SH AH0 N\n"
  "reprint R IY0 P R IH1 N T\n"
  "reprinted R IY0 P R IH1 N T IH0 D\n"
  "reproduce R IY2 P R AH0 D UW1 S\n"
  "reproduced R IY2 P R AH0 D UW1 S T\n"
  "reproduction R IY2 P R AH0 D AH1 K SH AH0 N\n"
  "reproductive R IY2 P R AH0 D AH1 K T IH0 V\n"
  "reptile R EH1 P T AY0 L\n"
  "reptiles R EH1 P T AY0 L Z\n"
  "republic R IY0 P AH1 B L AH0 K\n"
  "republican R IH0 P AH1 B L IH0 K AH0 N\n"
  "republicans R IH0 P AH1 B L IH0 K AH0 N Z\n"
  "reputable R EH1 P Y AH0 T AH0 B AH0 L\n"
  "reputation R EH2 P Y AH0 T EY1 SH AH0 N\n"
  "requirement R IH0 K W AY1 R M AH0 N T\n"
  "requirements R IH0 K W AY1 R M AH0 N T S\n"
  "res R EY1 Z\n"
  "resale R IY1 S EY2 L\n"
  "rescues R EH1 S K Y UW2 Z\n"
  "research R IY0 S ER1 CH\n"
  "researched R IY0 S ER1 CH T\n"
  "researcher R IY1 S ER0 CH ER0\n"
  "researchers R IY1 S ER0 CH ER0 Z\n"
  "researching R IY0 S ER1 CH IH0 NG\n"
  "resemblance R IH0 Z EH1 M B L AH0 N S\n"
  "resentment R IH0 Z EH1 N T M AH0 N T\n"
  "reservation R EH2 Z ER0 V EY1 SH AH0 N\n"
  "reservations R EH2 Z ER0 V EY1 SH AH0 N Z\n"
  "reservoir R EH1 Z AH0 V W AA2 R\n"
  "reservoirs R EH1 Z ER0 V W AA2 R Z\n"
  "reset R IY0 S EH1 T\n"
  "resided R IH0 Z AY1 D IH0 D\n"
  "residence R EH1 Z IH0 D AH0 N S\n"
  "residences R EH1 Z IH0 D AH0 N S IH0 Z\n"
  "residency R EH1 Z IH0 D AH0 N S IY0\n"
  "resident R EH1 Z IH0 D AH0 N T\n"
  "residential R EH2 Z IH0 D EH1 N SH AH0 L\n"
  "residents R EH1 Z IH0 D AH0 N T S\n"
  "residual R IH0 Z IH1 JH UW0 AH0 L\n"
  "residue R EH1 Z AH0 D UW2\n"
  "residues R EH1 Z AH0 D UW2 Z\n"
  "resignation R EH2 Z AH0 G N EY1 SH AH0 N\n"
  "resilience R IH0 Z IH1 L IY0 AH0 N S\n"
  "resilient R IH0 Z IH1 L Y AH0 N T\n"
  "resin R EH1 Z AH0 N\n"
  "resistance R IH0 Z IH1 S T AH0 N S\n"
  "resistant R IH0 Z IH1 S T AH0 N T\n"
  "resolution R EH2 Z AH0 L UW1 SH AH0 N\n"
  "resolutions R EH2 Z AH0 L UW1 SH AH0 N Z\n"
  "resonance R EH1 Z AH0 N AH0 N S\n"
  "resource R IY1 S AO0 R S\n"
  "resources R IY1 S AO0 R S IH0 Z\n"
  "respect R IH0 S P EH1 K T\n"
  "respectable R IH0 S P EH1 K T AH0 B AH0 L\n"
  "respected R IH0 S P EH1 K T IH0 D\n"
  "respectful R IH0 S P EH1 K T F AH0 L\n"
  "respectfully R IH0 S P EH1 K T F AH0 L IY0\n"
  "respecting R IY0 S P EH1 K T IH0 NG\n"
  "respective R IH0 S P EH1 K T IH0 V\n"
  "respectively R IH0 S P EH1 K T IH0 V L IY0\n"
  "respects R IH0 S P EH1 K T S\n"
  "respiratory R EH1 S P ER0 AH0 T AO2 R IY0\n"
  "respond R IH0 S P AA1 N D\n"
  "responded R IH0 S P AA1 N D IH0 D\n"
  "respondents R IH0 S P AA1 N D AH0 N T S\n"
  "responders R IH0 S P AA1 N D ER0 Z\n"
  "responding R IH0 S P AA1 N D IH0 NG\n"
  "responds R IH0 S P AA1 N D Z\n"
  "response R IH0 S P AA1 N S\n"
  "responses R IH0 S P AA1 N S IH0 Z\n"
  "responsibilities R IY0 S P AA2 N S AH0 B IH1 L AH0 T IY0 Z\n"
  "responsibility R IY0 S P AA2 N S AH0 B IH1 L AH0 T IY0\n"
  "responsible R IY0 S P AA1 N S AH0 B AH0 L\n"
  "responsive R IH0 S P AA1 N S IH0 V\n"
  "restart R IY0 S T AA1 R T\n"
  "restaurant R EH1 S T ER0 AA2 N T\n"
  "restaurants R EH1 S T ER0 AA2 N T S\n"
  "restless R EH1 S T L AH0 S\n"
  "restoration R EH2 S T ER0 EY1 SH AH0 N\n"
  "restore R IH0 S T AO1 R\n"
  "restored R IH0 S T AO1 R D\n"
  "restoring R IH0 S T AO1 R IH0 NG\n"
  "restrain R IY0 S T R EY1 N\n"
  "restrained R IY0 S T R EY1 N D\n"
  "restraining R IY0 S T R EY1 N IH0 NG\n"
  "restraint R IH0 S T R EY1 N T\n"
  "restraints R IH0 S T R EY1 N T S\n"
  "restrict R IY0 S T R IH1 K T\n"
  "restricted R IY0 S T R IH1 K T AH0 D\n"
  "restricting R IY0 S T R IH1 K T IH0 NG\n"
  "restriction R IY0 S T R IH1 K SH AH0 N\n"
  "restrictions R IY0 S T R IH1 K SH AH0 N Z\n"
  "restrictive R IY0 S T R IH1 K T IH0 V\n"
  "restructuring R IY0 S T R AH1 K CH ER0 IH0 NG\n"
  "resurgence R IY0 S ER1 JH AH0 N S\n"
  "resurrection R EH2 Z ER0 EH1 K SH AH0 N\n"
  "retaliation R IY0 T AE2 L IY0 EY1 SH AH0 N\n"
  "rethink R IY0 TH IH1 NG K\n"
  "retina R EH1 T AH0 N AH0\n"
  "retirement R IY0 T AY1 ER0 M AH0 N T\n"
  "retreat R IY0 T R IY1 T\n"
  "retreated R IY0 T R IY1 T AH0 D\n"
  "retreating R IY0 T R IY1 T IH0 NG\n"
  "retribution R EH2 T R AH0 B Y UW1 SH AH0 N\n"
  "retrieval R IH0 T R IY1 V AH0 L\n"
  "retrieve R IH0 T R IY1 V\n"
  "retrieved R IY0 T R IY1 V D\n"
  "retrospect R EH1 T R AH0 S P EH2 K T\n"
  "retrospective R EH2 T R AH0 S P EH1 K T IH0 V\n"
  "reunion R IY0 UW1 N Y AH0 N\n"
  "reunite R IY2 UW0 N AY1 T\n"
  "reunited R IY2 UW0 N AY1 T IH0 D\n"
  "reuse R IY0 Y UW1 S\n"
  "reuters R OY1 T ER0 Z\n"
  "revelation R EH2 V AH0 L EY1 SH AH0 N\n"
  "revelations R EH2 V AH0 L EY1 SH AH0 N Z\n"
  "revenue R EH1 V AH0 N UW2\n"
  "revenues R EH1 V AH0 N UW2 Z\n"
  "revered R IH0 V IH1 R D\n"
  "reverend R EH1 V ER0 AH0 N D\n"
  "reversible R IH0 V ER1 S AH0 B AH0 L\n"
  "revised R IH0 V AY1 Z D\n"
  "revisited R IY0 V IH1 Z AH0 T IH0 D\n"
  "revival R IH0 V AY1 V AH0 L\n"
  "revive R IH0 V AY1 V\n"
  "revived R IH0 V AY1 V D\n"
  "revolt R IH0 V OW1 L T\n"
  "revolution R EH2 V AH0 L UW1 SH AH0 N\n"
  "revolutionary R EH2 V AH0 L UW1 SH AH0 N EH2 R IY0\n"
  "revolutions R EH2 V AH0 L UW1 SH AH0 N Z\n"
  "revolver R IH0 V AA1 L V ER0\n"
  "rewrite R IY0 R AY1 T\n"
  "rey R EY1\n"
  "reyes R EY1 IH0 S\n"
  "reynolds R EH1 N AH0 L D Z\n"
  "rhetoric R EH1 T ER0 IH0 K\n"
  "rhetorical R IH0 T AO1 R IH0 K AH0 L\n"
  "rhine R AY1 N\n"
  "rhino R AY1 N OW2\n"
  "rhode R OW1 D\n"
  "rhodes R OW1 D Z\n"
  "rhyme R AY1 M\n"
  "rhymes R AY1 M Z\n"
  "rhys R IY1 S\n"
  "rhythm R IH1 DH AH0 M\n"
  "rhythmic R IH1 DH M IH0 K\n"
  "rhythms R IH1 DH AH0 M Z\n"
  "ribbons R IH1 B AH0 N Z\n"
  "rica R IY1 K AH0\n"
  "rican R IY1 K AH0 N\n"
  "richard R IH1 CH ER0 D\n"
  "richards R IH1 CH ER0 D Z\n"
  "richardson R IH1 CH ER0 D S AH0 N\n"
  "richest R IH1 CH AH0 S T\n"
  "richmond R IH1 CH M AH0 N D\n"
  "richness R IH1 CH N AH0 S\n"
  "rico R IY1 K OW0\n"
  "ridden R IH1 D AH0 N\n"
  "ridicule R IH1 D AH0 K Y UW2 L\n"
  "ridiculous R IH0 D IH1 K Y AH0 L AH0 S\n"
  "ridiculously R AH0 D IH1 K Y AH0 L AH0 S L IY0\n"
  "rifle R AY1 F AH0 L\n"
  "rifles R AY1 F AH0 L Z\n"
  "righteous R AY1 CH AH0 S\n"
  "righteousness R AY1 CH AH0 S N AH0 S\n"
  "rightful R AY1 T F AH0 L\n"
  "rigid R IH1 JH AH0 D\n"
  "rigorous R IH1 G ER0 AH0 S\n"
  "rihanna R IY2 HH AA1 N AH0\n"
  "ringing R IH1 NG IH0 NG\n"
  "rio R IY1 OW0\n"
  "riot R AY1 AH0 T\n"
  "rioting R AY1 AH0 T IH0 NG\n"
  "riots R AY1 AH0 T S\n"
  "risen R IH1 Z AH0 N\n"
  "rita R IY1 T AH0\n"
  "rival R AY1 V AH0 L\n"
  "rivalry R AY1 V AH0 L R IY0\n"
  "rivals R AY1 V AH0 L Z\n"
  "river R IH1 V ER0\n"
  "rivera R IH0 V EH1 R AH0\n"
  "rivers R IH1 V ER0 Z\n"
  "riviera R IH2 V IY0 EH1 R AH0\n"
  "rna AA2 R EH2 N EY1\n"
  "roar R AO1 R\n"
  "roaring R AO1 R IH0 NG\n"
  "roberto R AH0 B EH1 R T OW0\n"
  "robinson R AA1 B AH0 N S AH0 N\n"
  "robot R OW1 B AA2 T\n"
  "robotic R OW2 B AA1 T IH0 K\n"
  "robotics R OW2 B AA1 T IH0 K S\n"
  "robots R OW1 B AA2 T S\n"
  "robust R OW0 B AH1 S T\n"
  "roche R OW1 CH\n"
  "rockefeller R AA1 K AH0 F EH2 L ER0\n"
  "rocket R AA1 K AH0 T\n"
  "rockets R AA1 K AH0 T S\n"
  "rockies R AA1 K IY0 Z\n"
  "rockstar R AA1 K S T AA2 R\n"
  "rodents R OW1 D AH0 N T S\n"
  "rodeo R OW1 D IY0 OW2\n"
  "rodrigo R AH0 D R IY1 G OW0\n"
  "rodriguez R AA0 D R IY1 G EH0 Z\n"
  "roger R AA1 JH ER0\n"
  "rogue R OW1 G\n"
  "roland R OW1 L AH0 N D\n"
  "rolex R OW1 L EH0 K S\n"
  "roll R OW1 L\n"
  "rolled R OW1 L D\n"
  "roller R OW1 L ER0\n"
  "rollers R OW1 L ER0 Z\n"
  "rolling R OW1 L IH0 NG\n"
  "rolls R OW1 L Z\n"
  "roma R OW1 M AA0\n"
  "roman R OW1 M AH0 N\n"
  "romance R OW0 M AE1 N S\n"
  "romania R OW0 M EY1 N IY0 AH0\n"
  "romanian R OW0 M EY1 N IY0 AH0 N\n"
  "romans R OW1 M AH0 N Z\n"
  "romantic R OW0 M AE1 N T IH0 K\n"
  "romeo R OW1 M IY0 OW2\n"
  "romero R OW0 M EH1 R OW0\n"
  "ron R AA1 N\n"
  "ronald R AA1 N AH0 L D\n"
  "ronaldo R OW0 N AA1 L D OW0\n"
  "ronnie R AA1 N IY0\n"
  "rookies R UH1 K IY0 Z\n"
  "roosevelt R OW1 Z AH0 V EH2 L T\n"
  "ros R AO1 S\n"
  "rosa R OW1 Z AH0\n"
  "rosemary R OW1 Z M EH2 R IY0\n"
  "rosen R OW1 Z AH0 N\n"
  "rosenberg R OW1 Z AH0 N B ER0 G\n"
  "rossi R AO1 S IY0\n"
  "rosy R OW1 Z IY0\n"
  "rotary R OW1 T ER0 IY0\n"
  "rotate R OW1 T EY2 T\n"
  "rotated R OW1 T EY2 T IH0 D\n"
  "rotating R OW1 T EY2 T IH0 NG\n"
  "rotation R OW0 T EY1 SH AH0 N\n"
  "roth R AO1 TH\n"
  "rotor R OW1 T ER0\n"
  "rotten R AA1 T AH0 N\n"
  "rouge R UW1 ZH\n"
  "roulette R UW0 L EH1 T\n"
  "roundabout R AW1 N D AH0 B AW2 T\n"
  "roundup R AW1 N D AH2 P\n"
  "routine R UW0 T IY1 N\n"
  "routinely R UW0 T IY1 N L IY0\n"
  "routines R UW0 T IY1 N Z\n"
  "routledge R AW1 T L IH0 JH\n"
  "rover R OW1 V ER0\n"
  "rovers R OW1 V ER0 Z\n"
  "rowan R OW1 AH0 N\n"
  "rowland R OW1 L AH0 N D\n"
  "royale R OY0 AE1 L\n"
  "royalties R OY1 AH0 L T IY0 Z\n"
  "royalty R OY1 AH0 L T IY0\n"
  "rpm AA1 R P IY1 EH1 M\n"
  "rubio R UW1 B IY0 OW0\n"
  "ruby R UW1 B IY0\n"
  "rudolph R UW1 D AO0 L F\n"
  "rudy R UW1 D IY0\n"
  "rugged R AH1 G AH0 D\n"
  "ruined R UW1 AH0 N D\n"
  "ruining R UW1 IH0 N IH0 NG\n"
  "rumored R UW1 M ER0 D\n"
  "rumour R UW1 M ER0\n"
  "rumours R UW1 M ER0 Z\n"
  "runaway R AH1 N AH0 W EY2\n"
  "runoff R AH1 N AO2 F\n"
  "rupees R UW0 P IY1 Z\n"
  "russell R AH1 S AH0 L\n"
  "russia R AH1 SH AH0\n"
  "russian R AH1 SH AH0 N\n"
  "russians R AH1 SH AH0 N Z\n"
  "rutgers R AH1 T G ER0 Z\n"
  "ruth R UW1 TH\n"
  "rutherford R AH1 TH ER0 F ER0 D\n"
  "ruthless R UW1 TH L AH0 S\n"
  "rwanda R AH0 W AA1 N D AH0\n"
  "ryan R AY1 AH0 N\n"
  "rye R AY1\n"
  "s EH1 S\n"
  "sa S AA1\n"
  "sabbath S AE1 B AH0 TH\n"
  "sabotage S AE1 B AH0 T AA2 ZH\n"
  "sabrina S AH0 B R IY1 N AH0\n"
  "sachs S AE1 K S\n"
  "sacramento S AE2 K R AH0 M EH1 N T OW0\n"
  "sacred S EY1 K R AH0 D\n"
  "sacrifice S AE1 K R AH0 F AY2 S\n"
  "sacrificed S AE1 K R AH0 F AY2 S T\n"
  "sacrifices S AE1 K R AH0 F AY2 S IH0 Z\n"
  "sacrificing S AE1 K R AH0 F AY2 S IH0 NG\n"
  "saddam S AA1 D AH0 M\n"
  "sadie S AE1 D IY0\n"
  "sadness S AE1 D N AH0 S\n"
  "safari S AH0 F AA1 R IY0\n"
  "safeguard S EY1 F G AA2 R D\n"
  "safeguards S EY1 F G AA2 R D Z\n"
  "safest S EY1 F AH0 S T\n"
  "safety S EY1 F T IY0\n"
  "saga S AA1 G AH0\n"
  "sahara S AH0 HH EH1 R AH0\n"
  "saharan S AE1 HH ER0 AH0 N\n"
  "sai S AY1\n"
  "sakura S AE0 K UH1 R AA2\n"
  "salad S AE1 L AH0 D\n"
  "salads S AE1 L AH0 D Z\n"
  "salaries S AE1 L ER0 IY0 Z\n"
  "salary S AE1 L ER0 IY0\n"
  "salem S EY1 L AH0 M\n"
  "salesman S EY1 L Z M AH0 N\n"
  "saline S AH0 L IY1 N\n"
  "salisbury S AE1 L Z B ER0 IY0\n"
  "saliva S AH0 L AY1 V AH0\n"
  "sally S AE1 L IY0\n"
  "salman S AE1 M AH0 N\n"
  "salmon S AE1 M AH0 N\n"
  "salon S AH0 L AA1 N\n"
  "saloon S AH0 L UW1 N\n"
  "salsa S AO1 L S AH0\n"
  "salute S AH0 L UW1 T\n"
  "salvador S AE1 L V AH0 D AO2 R\n"
  "salvage S AE1 L V AH0 JH\n"
  "salvation S AE0 L V EY1 SH AH0 N\n"
  "sama S AA1 M AH0\n"
  "samantha S AH0 M AE1 N TH AH0\n"
  "sami S AE1 M IY0\n"
  "samoa S AH0 M OW1 AH0\n"
  "sampling S AE1 M P L IH0 NG\n"
  "samsung S AE1 M S AH2 NG\n"
  "samuel S AE1 M Y UW0 L\n"
  "samurai S AE1 M UH0 R AY2\n"
  "sanction S AE1 NG K SH AH0 N\n"
  "sanctioned S AE1 NG K SH AH0 N D\n"
  "sanctions S AE1 NG K SH AH0 N Z\n"
  "sanctuary S AE1 NG K CH UW0 EH2 R IY0\n"
  "sandra S AE1 N D R AH0\n"
  "sanford S AE1 N F ER0 D\n"
  "sanitary S AE1 N IH0 T EH2 R IY0\n"
  "sanity S AE1 N AH0 T IY0\n"
  "santa S AE1 N T AH0\n"
  "santiago S AE2 N T IY0 AA1 G OW0\n"
  "santo S AE1 N T OW0\n"
  "santos S AE1 N T OW0 S\n"
  "sao S AW1\n"
  "sapphire S AE1 F AY0 ER0\n"
  "sara S EH1 R AH0\n"
  "sarah S EH1 R AH0\n"
  "sarcasm S AA1 R K AE2 Z AH0 M\n"
  "sas S AE1 S\n"
  "sasha S AE1 SH AH0\n"
  "saskatchewan S AE0 S K AE1 CH AH0 W AO2 N\n"
  "satan S EY1 T AH0 N\n"
  "satanic S AH0 T AE1 N IH0 K\n"
  "satellite S AE1 T AH0 L AY2 T\n"
  "satellites S AE1 T AH0 L AY2 T S\n"
  "satin S AE1 T AH0 N\n"
  "satire S AE1 T AY2 ER0\n"
  "satirical S AH0 T IH1 R AH0 K AH0 L\n"
  "satisfactory S AE2 T AH0 S F AE1 K T R IY0\n"
  "satisfy S AE1 T AH0 S F AY2\n"
  "satisfying S AE1 T IH0 S F AY2 IH0 NG\n"
  "saturation S AE2 CH ER0 EY1 SH AH0 N\n"
  "saturday S AE1 T ER0 D IY0\n"
  "saturdays S AE1 T ER0 D IY0 Z\n"
  "saudi S AO1 D IY0\n"
  "sauna S AO1 N AH0\n"
  "sausage S AO1 S AH0 JH\n"
  "sausages S AO1 S IH0 JH IH0 Z\n"
  "savannah S AH0 V AE1 N AH0\n"
  "savings S EY1 V IH0 NG Z\n"
  "savior S EY1 V Y ER0\n"
  "sawyer S AO1 Y ER0\n"
  "say S EY1\n"
  "says S EH1 Z\n"
  "scalp S K AE1 L P\n"
  "scan S K AE1 N\n"
  "scandalous S K AE1 N D AH0 L AH0 S\n"
  "scandinavia S K AE2 N D IH0 N EY1 V IY0 AH0\n"
  "scandinavian S K AE2 N D IH0 N EY1 V IY0 AH0 N\n"
  "scarborough S K AA1 R B ER2 OW0\n"
  "scarce S K EH1 R S\n"
  "scarcely S K EH1 R S L IY0\n"
  "scarcity S K EH1 R S IH0 T IY0\n"
  "scarlet S K AA1 R L AH0 T\n"
  "scarlett S K AA1 R L IH0 T\n"
  "scarred S K AA1 R D\n"
  "scary S K EH1 R IY0\n"
  "scattered S K AE1 T ER0 D\n"
  "scattering S K AE1 T ER0 IH0 NG\n"
  "scenario S IH0 N EH1 R IY0 OW0\n"
  "scenarios S IH0 N EH1 R IY0 OW0 Z\n"
  "scenery S IY1 N ER0 IY0\n"
  "scenic S IY1 N IH0 K\n"
  "schedule S K EH1 JH UH0 L\n"
  "scheduled S K EH1 JH UH0 L D\n"
  "schedules S K EH1 JH UH0 L Z\n"
  "scheduling S K EH1 JH UH0 L IH0 NG\n"
  "schizophrenia S K IH2 T S AH0 F R IY1 N IY0 AH0\n"
  "schmidt SH M IH1 T\n"
  "schneider SH N AY1 D ER0\n"
  "scholarly S K AA1 L ER0 L IY0\n"
  "scholars S K AA1 L ER0 Z\n"
  "scholarship S K AA1 L ER0 SH IH2 P\n"
  "scholarships S K AA1 L ER0 SH IH2 P S\n"
  "schultz SH UH1 L T S\n"
  "schwartz SH W AO1 R T S\n"
  "sci S IY1\n"
  "science S AY1 AH0 N S\n"
  "sciences S AY1 AH0 N S AH0 Z\n"
  "scientific S AY2 AH0 N T IH1 F IH0 K\n"
  "scientifically S AY2 AH0 N T IH1 F IH0 K AH0 L IY0\n"
  "scientist S AY1 AH0 N T IH0 S T\n"
  "scientists S AY1 AH0 N T IH0 S T S\n"
  "scientology S AY2 AH0 N T AA1 L AH0 JH IY0\n"
  "scissors S IH1 Z ER0 Z\n"
  "sclerosis S K L ER0 OW1 S AH0 S\n"
  "scorpion S K AO1 R P IY0 AH0 N\n"
  "scotia S K OW1 SH AH0\n"
  "scotland S K AA1 T L AH0 N D\n"
  "screwed S K R UW1 D\n"
  "screwing S K R UW1 IH0 NG\n"
  "scroll S K R OW1 L\n"
  "scrolling S K R OW1 L IH0 NG\n"
  "scrolls S K R OW1 L Z\n"
  "scrutiny S K R UW1 T AH0 N IY0\n"
  "scuba S K UW1 B AH0\n"
  "se S EY1\n"
  "seafood S IY1 F UW2 D\n"
  "seamless S IY1 M L AH0 S\n"
  "sean SH AO1 N\n"
  "search S ER1 CH\n"
  "searched S ER1 CH T\n"
  "searches S ER1 CH IH0 Z\n"
  "searching S ER1 CH IH0 NG\n"
  "sears S IH1 R Z\n"
  "seaside S IY1 S AY2 D\n"
  "seasoned S IY1 Z AH0 N D\n"
  "seasoning S IY1 Z AH0 N IH0 NG\n"
  "seattle S IY0 AE1 T AH0 L\n"
  "sebastian S AH0 B AE1 S CH AH0 N\n"
  "secession S IH0 S EH1 SH AH0 N\n"
  "second S EH1 K AH0 N D\n"
  "secondary S EH1 K AH0 N D EH2 R IY0\n"
  "secondly S EH1 K AH0 N D L IY0\n"
  "seconds S EH1 K AH0 N D Z\n"
  "secrecy S IY1 K R AH0 S IY0\n"
  "secret S IY1 K R AH0 T\n"
  "secretariat S EH2 K R IH0 T EH1 R IY0 AH0 T\n"
  "secretaries S EH1 K R AH0 T EH2 R IY0 Z\n"
  "secretary S EH1 K R AH0 T EH2 R IY0\n"
  "secretive S IY1 K R AH0 T IH0 V\n"
  "secretly S IY1 K R IH0 T L IY0\n"
  "secrets S IY1 K R AH0 T S\n"
  "sectarian S EH0 K T EH1 R IY0 AH0 N\n"
  "secular S EH1 K Y AH0 L ER0\n"
  "secure S IH0 K Y UH1 R\n"
  "secured S IH0 K Y UH1 R D\n"
  "securely S IH0 K Y UH1 R L IY0\n"
  "securing S IH0 K Y UH1 R IH0 NG\n"
  "securities S IH0 K Y UH1 R AH0 T IY0 Z\n"
  "security S IH0 K Y UH1 R AH0 T IY0\n"
  "sedan S AH0 D AE1 N\n"
  "sediment S EH1 D AH0 M AH0 N T\n"
  "sediments S EH1 D AH0 M AH0 N T S\n"
  "see S IY1\n"
  "segregated S EH1 G R AH0 G EY2 T IH0 D\n"
  "segregation S EH2 G R AH0 G EY1 SH AH0 N\n"
  "seinfeld S AY1 N F EH0 L D\n"
  "seismic S AY1 Z M IH0 K\n"
  "seizure S IY1 ZH ER0\n"
  "seizures S IY1 ZH ER0 Z\n"
  "select S AH0 L EH1 K T\n"
  "selected S AH0 L EH1 K T IH0 D\n"
  "selecting S AH0 L EH1 K T IH0 NG\n"
  "selection S AH0 L EH1 K SH AH0 N\n"
  "selections S AH0 L EH1 K SH AH0 N Z\n"
  "selective S AH0 L EH1 K T IH0 V\n"
  "selectively S AH0 L EH1 K T IH0 V L IY0\n"
  "selects S AH0 L EH1 K T S\n"
  "selena S AH0 L IY1 N AH0\n"
  "selfies S EH1 L F IY2 Z\n"
  "selfless S EH1 L F L AH0 S\n"
  "semantic S IH0 M AE1 N T IH0 K\n"
  "semantics S IH0 M AE1 N T IH0 K S\n"
  "semen S IY1 M AH0 N\n"
  "semester S AH0 M EH1 S T ER0\n"
  "semi S EH1 M IY0\n"
  "semiconductor S EH2 M IY0 K AH0 N D AH1 K T ER0\n"
  "semifinals S EH2 M IY0 F AY1 N AH0 L Z\n"
  "seminal S EH1 M AH0 N AH0 L\n"
  "seminar S EH1 M AH0 N AA2 R\n"
  "seminars S EH1 M AH0 N AA2 R Z\n"
  "seminary S EH1 M AH0 N EH2 R IY0\n"
  "semitic S AH0 M IH1 T IH0 K\n"
  "semitism S EH1 M IH0 T IH2 Z AH0 M\n"
  "senate S EH1 N AH0 T\n"
  "senator S EH1 N AH0 T ER0\n"
  "senators S EH1 N AH0 T ER0 Z\n"
  "senegal S EH2 N AH0 G AO1 L\n"
  "senior S IY1 N Y ER0\n"
  "seniors S IY1 N Y ER0 Z\n"
  "senseless S EH1 N S L AH0 S\n"
  "sensible S EH1 N S AH0 B AH0 L\n"
  "sensory S EH1 N S ER0 IY0\n"
  "sensual S EH1 N SH AH0 W AH0 L\n"
  "sentence S EH1 N T AH0 N S\n"
  "sentenced S EH1 N T AH0 N S T\n"
  "sentences S EH1 N T AH0 N S AH0 Z\n"
  "sentencing S EH1 N T AH0 N S IH0 NG\n"
  "sentiment S EH1 N T AH0 M AH0 N T\n"
  "sentimental S EH2 N T AH0 M EH1 N T AH0 L\n"
  "sentiments S EH1 N T AH0 M AH0 N T S\n"
  "sentinel S EH1 N T AH0 N AH0 L\n"
  "seoul S OW1 L\n"
  "separate S EH1 P ER0 EY2 T\n"
  "separated S EH1 P ER0 EY2 T IH0 D\n"
  "separately S EH1 P ER0 AH0 T L IY0\n"
  "separates S EH1 P ER0 EY2 T S\n"
  "separating S EH1 P ER0 EY2 T IH0 NG\n"
  "separation S EH2 P ER0 EY1 SH AH0 N\n"
  "sequel S IY1 K W AH0 L\n"
  "sequels S IY1 K W AH0 L Z\n"
  "sequence S IY1 K W AH0 N S\n"
  "sequences S IY1 K W AH0 N S AH0 Z\n"
  "sequencing S IY1 K W AH0 N S IH0 NG\n"
  "sequential S AH0 K W EH1 N SH AH0 L\n"
  "serbia S ER1 B IY0 AH0\n"
  "serbian S ER1 B IY0 AH0 N\n"
  "serena S AH0 R IY1 N AH0\n"
  "serene S ER0 IY1 N\n"
  "serenity S ER0 EH1 N AH0 T IY0\n"
  "sergeant S AA1 R JH AH0 N T\n"
  "sergei S ER0 G EY1\n"
  "sergio S ER1 JH Y OW2\n"
  "serial S IH1 R IY2 AH0 L\n"
  "series S IH1 R IY0 Z\n"
  "serious S IH1 R IY0 AH0 S\n"
  "seriously S IH1 R IY0 AH0 S L IY0\n"
  "seriousness S IH1 R IY0 AH0 S N AH0 S\n"
  "sermons S ER1 M AH0 N Z\n"
  "serotonin S ER0 AH0 T OW1 N IH0 N\n"
  "serpent S ER1 P AH0 N T\n"
  "serum S IH1 R AH0 M\n"
  "servant S ER1 V AH0 N T\n"
  "servants S ER1 V AH0 N T S\n"
  "sesame S EH1 S AH0 M IY0\n"
  "settlement S EH1 T AH0 L M AH0 N T\n"
  "settlements S EH1 T AH0 L M AH0 N T S\n"
  "setup S EH1 T AH2 P\n"
  "seven S EH1 V AH0 N\n"
  "seventeen S EH1 V AH0 N T IY1 N\n"
  "seventeenth S EH1 V AH0 N T IY1 N TH\n"
  "seventh S EH1 V AH0 N TH\n"
  "seventies S EH1 V AH0 N T IY0 Z\n"
  "seventy S EH1 V AH0 N T IY0\n"
  "severe S AH0 V IH1 R\n"
  "severed S EH1 V ER0 D\n"
  "severely S AH0 V IH1 R L IY0\n"
  "severity S IH0 V EH1 R IH0 T IY0\n"
  "sew S OW1\n"
  "sewer S UW1 ER0\n"
  "sewing S OW1 IH0 NG\n"
  "sexes S EH1 K S AH0 Z\n"
  "sexism S EH1 K S IH0 Z AH0 M\n"
  "sexual S EH1 K SH UW0 AH0 L\n"
  "sexuality S EH2 K SH UW0 AE1 L AH0 T IY0\n"
  "sexually S EH1 K SH UW0 AH0 L IY0\n"
  "sgt S AA1 R JH AH0 N T\n"
  "sha SH AA1\n"
  "shah SH AA1\n"
  "shaken SH EY1 K AH0 N\n"
  "shakespeare SH EY1 K S P IY2 R\n"
  "shall SH AE1 L\n"
  "shallow SH AE1 L OW0\n"
  "shalt SH AE1 L T\n"
  "shameful SH EY1 M F AH0 L\n"
  "shameless SH EY1 M L AH0 S\n"
  "shanghai SH AE1 NG HH AY1\n"
  "shapiro SH AH0 P IH1 R OW0\n"
  "shareholder SH EH1 R HH OW2 L D ER0\n"
  "shareholders SH EH1 R HH OW2 L D ER0 Z\n"
  "sharia SH AA1 R IY0 AH0\n"
  "sharif SH ER0 IY1 F\n"
  "sharma SH AA1 R M AH0\n"
  "shattered SH AE1 T ER0 D\n"
  "shattering SH AE1 T ER0 IH0 NG\n"
  "shea SH EY1\n"
  "shear SH IH1 R\n"
  "sheer SH IH1 R\n"
  "sheila SH IY1 L AH0\n"
  "sheltered SH EH1 L T ER0 D\n"
  "shepard SH EH1 P ER0 D\n"
  "shepherd SH EH1 P ER0 D\n"
  "sheppard SH EH1 P ER0 D\n"
  "sheridan SH EH1 R IH0 D AH0 N\n"
  "sherman SH ER1 M AH0 N\n"
  "sherry SH EH1 R IY0\n"
  "shi SH IY1\n"
  "shia SH IY1 AH0\n"
  "shipment SH IH1 P M AH0 N T\n"
  "shipments SH IH1 P M AH0 N T S\n"
  "shipyard SH IH1 P Y AA2 R D\n"
  "shiva SH IY1 V AH0\n"
  "shoe SH UW1\n"
  "shoes SH UW1 Z\n"
  "shoreline SH AO1 R L AY2 N\n"
  "shortcomings SH AO1 R T K AH2 M IH0 NG Z\n"
  "shortcut SH AO1 R T K AH2 T\n"
  "shorten SH AO1 R T AH0 N\n"
  "shortened SH AO1 R T AH0 N D\n"
  "shortest SH AO1 R T IH0 S T\n"
  "shotgun SH AA1 T G AH2 N\n"
  "shoulder SH OW1 L D ER0\n"
  "shoulders SH OW1 L D ER0 Z\n"
  "shovel SH AH1 V AH0 L\n"
  "showdown SH OW1 D AW2 N\n"
  "shower SH AW1 ER0\n"
  "showers SH AW1 ER0 Z\n"
  "showtime SH OW1 T AY2 M\n"
  "shredded SH R EH1 D IH0 D\n"
  "shri SH R IY1\n"
  "shutdown SH AH1 T D AW2 N\n"
  "si S IY1\n"
  "siberia S AY0 B IH1 R IY0 AH0\n"
  "siberian S AY0 B IH1 R IY0 AH0 N\n"
  "sibling S IH1 B L IH0 NG\n"
  "sicily S IH1 S AH0 L IY0\n"
  "sickening S IH1 K AH0 N IH0 NG\n"
  "sickness S IH1 K N AH0 S\n"
  "sideline S AY1 D L AY2 N\n"
  "sidelines S AY1 D L AY2 N Z\n"
  "sidewalk S AY1 D W AO2 K\n"
  "sidewalks S AY1 D W AO2 K S\n"
  "sideways S AY1 D W EY2 Z\n"
  "siemens S IY1 M AH0 N Z\n"
  "sierra S IY0 EH1 R AH0\n"
  "sighs S AY1 Z\n"
  "sigma S IH1 G M AH0\n"
  "signal S IH1 G N AH0 L\n"
  "signaling S IH1 G N AH0 L IH0 NG\n"
  "signalling S IH1 G N AH0 L IH0 NG\n"
  "signature S IH1 G N AH0 CH ER0\n"
  "signatures S IH1 G N AH0 CH ER0 Z\n"
  "significance S AH0 G N IH1 F IH0 K AH0 N S\n"
  "significant S AH0 G N IH1 F IH0 K AH0 N T\n"
  "significantly S IH0 G N IH1 F IH0 K AH0 N T L IY0\n"
  "signifies S IH1 G N AH0 F AY2 Z\n"
  "signings S AY1 N IH0 NG Z\n"
  "sikh S IY1 K\n"
  "silence S AY1 L AH0 N S\n"
  "silenced S AY1 L AH0 N S T\n"
  "silent S AY1 L AH0 N T\n"
  "silently S AY1 L AH0 N T L IY0\n"
  "silhouette S IH2 L AH0 W EH1 T\n"
  "silica S IH1 L AH0 K AH0\n"
  "silicon S IH1 L AH0 K AH0 N\n"
  "silicone S IH1 L AH0 K OW2 N\n"
  "silva S IH1 L V AH0\n"
  "similar S IH1 M AH0 L ER0\n"
  "similarities S IH2 M AH0 L EH1 R AH0 T IY0 Z\n"
  "similarity S IH2 M AH0 L EH1 R AH0 T IY0\n"
  "similarly S IH1 M AH0 L ER0 L IY0\n"
  "simmons S IH1 M AH0 N Z\n"
  "simon S AY1 M AH0 N\n"
  "simplest S IH1 M P L AH0 S T\n"
  "simplex S IH1 M P L EH2 K S\n"
  "simplified S IH1 M P L AH0 F AY2 D\n"
  "simplify S IH1 M P L AH0 F AY2\n"
  "simpsons S IH1 M P S AH0 N Z\n"
  "simulate S IH1 M Y AH0 L AH0 T\n"
  "simulated S IH1 M Y AH0 L EY2 T IH0 D\n"
  "simulation S IH2 M Y AH0 L EY1 SH AH0 N\n"
  "simulator S IH1 M Y AH0 L EY2 T ER0\n"
  "simultaneous S AY2 M AH0 L T EY1 N IY0 AH0 S\n"
  "simultaneously S AY2 M AH0 L T EY1 N IY0 AH0 S L IY0\n"
  "sinai S AY1 N AY2\n"
  "sinatra S AH0 N AA1 T R AH0\n"
  "sincere S IH0 N S IH1 R\n"
  "sincerely S IH0 N S IH1 R L IY0\n"
  "sincerity S IH0 N S EH1 R AH0 T IY0\n"
  "sinful S IH1 N F AH0 L\n"
  "singapore S IH1 NG AH0 P AO2 R\n"
  "singer S IH1 NG ER0\n"
  "singers S IH1 NG ER0 Z\n"
  "singing S IH1 NG IH0 NG\n"
  "singular S IH1 NG G Y AH0 L ER0\n"
  "sinus S AY1 N AH0 S\n"
  "sioux S UW1\n"
  "sire S AY1 ER0\n"
  "siren S AY1 R AH0 N\n"
  "sirens S AY1 R AH0 N Z\n"
  "siri S IH1 R IY0\n"
  "sis S IH1 S\n"
  "sitcom S IH1 T K AA2 M\n"
  "six S IH1 K S\n"
  "sixteen S IH0 K S T IY1 N\n"
  "sixties S IH1 K S T IY0 Z\n"
  "sixty S IH1 K S T IY0\n"
  "sizable S AY1 Z AH0 B AH0 L\n"
  "skeletal S K EH1 L AH0 T AH0 L\n"
  "skeleton S K EH1 L AH0 T AH0 N\n"
  "skeletons S K EH1 L AH0 T AH0 N Z\n"
  "skepticism S K EH1 P T IH0 S IH2 Z AH0 M\n"
  "ski S K IY1\n"
  "skiing S K IY1 IH0 NG\n"
  "skye S K AY1\n"
  "skyline S K AY1 L AY2 N\n"
  "skype S K AY1 P\n"
  "slaughtered S L AO1 T ER0 D\n"
  "slavery S L EY1 V ER0 IY0\n"
  "slightest S L AY1 T AH0 S T\n"
  "slogan S L OW1 G AH0 N\n"
  "slogans S L OW1 G AH0 N Z\n"
  "slovakia S L OW2 V AA1 K IY2 AH0\n"
  "slovenia S L OW2 V IY1 N IY0 AH0\n"
  "smallest S M AO1 L AH0 S T\n"
  "smartest S M AA1 R T AH0 S T\n"
  "smear S M IH1 R\n"
  "smithsonian S M IH0 TH S OW1 N IY0 AH0 N\n"
  "smokers S M OW1 K ER0 Z\n"
  "smokey S M OW1 K IY0\n"
  "smoky S M OW1 K IY0\n"
  "smooth S M UW1 DH\n"
  "smoothly S M UW1 DH L IY0\n"
  "sms EH2 S EH2 M EH1 S\n"
  "snowden S N OW1 D AH0 N\n"
  "soar S AO1 R\n"
  "soaring S AO1 R IH0 NG\n"
  "soccer S AA1 K ER0\n"
  "socialism S OW1 SH AH0 L IH2 Z AH0 M\n"
  "socialist S OW1 SH AH0 L AH0 S T\n"
  "socialists S OW1 SH AH0 L AH0 S T S\n"
  "societal S AH0 S AY1 IH0 T AH0 L\n"
  "societies S AH0 S AY1 AH0 T IY0 Z\n"
  "society S AH0 S AY1 AH0 T IY0\n"
  "socio S OW1 S IY0 OW0\n"
  "socioeconomic S OW0 S IY2 OW2 EH2 K AH0 N AA1 M IH0 K\n"
  "sociological S OW2 S IY0 AH0 L AA1 JH IH0 K AH0 L\n"
  "sociology S OW2 S IY0 AA1 L AH0 JH IY0\n"
  "socket S AA1 K AH0 T\n"
  "socrates S AA1 K R AH0 T IY2 Z\n"
  "soda S OW1 D AH0\n"
  "sodium S OW1 D IY0 AH0 M\n"
  "sofa S OW1 F AH0\n"
  "sofia S OW0 F IY1 AH0\n"
  "soften S AA1 F AH0 N\n"
  "software S AO1 F T W EH2 R\n"
  "soho S OW1 HH OW0\n"
  "solace S AA1 L AH0 S\n"
  "solar S OW1 L ER0\n"
  "soldier S OW1 L JH ER0\n"
  "soldiers S OW1 L JH ER0 Z\n"
  "solely S OW1 AH0 L IY0\n"
  "solemn S AA1 L AH0 M\n"
  "solicitor S AH0 L IH1 S AH0 T ER0\n"
  "solicitors S AH0 L IH1 S AH0 T ER0 Z\n"
  "solid S AA1 L AH0 D\n"
  "solidarity S AA2 L AH0 D EH1 R AH0 T IY0\n"
  "solids S AA1 L AH0 D Z\n"
  "solitary S AA1 L AH0 T EH2 R IY0\n"
  "solitude S AA1 L AH0 T UW2 D\n"
  "solo S OW1 L OW2\n"
  "solos S OW1 L OW0 Z\n"
  "soluble S AA1 L Y AH0 B AH0 L\n"
  "solution S AH0 L UW1 SH AH0 N\n"
  "solutions S AH0 L UW1 SH AH0 N Z\n"
  "solvent S AA1 L V AH0 N T\n"
  "somali S AH0 M AA1 L IY0\n"
  "somalia S AH0 M AA1 L IY0 AH0\n"
  "someone S AH1 M W AH2 N\n"
  "somerset S AH1 M ER0 S EH2 T\n"
  "sometime S AH1 M T AY2 M\n"
  "sometimes S AH0 M T AY1 M Z\n"
  "somewhat S AH1 M W AH1 T\n"
  "sonar S OW1 N AA0 R\n"
  "sonia S OW1 N Y AA2\n"
  "sonic S AA1 N IH0 K\n"
  "sony S OW1 N IY0\n"
  "soothing S UW1 DH IH0 NG\n"
  "sophia S OW0 F IY1 AH0\n"
  "sophie S OW1 F IY0\n"
  "sophisticated S AH0 F IH1 S T AH0 K EY2 T IH0 D\n"
  "sophistication S AH0 F IH2 S T AH0 K EY1 SH AH0 N\n"
  "sophomore S AA1 F M AO2 R\n"
  "soprano S AH0 P R AA1 N OW0\n"
  "sorority S ER0 AO1 R AH0 T IY0\n"
  "sorrow S AA1 R OW0\n"
  "sorry S AA1 R IY0\n"
  "sos EH2 OW2 EH1 S\n"
  "sotto S AA1 T OW0\n"
  "soul S OW1 L\n"
  "souls S OW1 L Z\n"
  "sour S AW1 ER0\n"
  "sources S AO1 R S AH0 Z\n"
  "southampton S AW2 TH HH AE1 M P T AH0 N\n"
  "southern S AH1 DH ER0 N\n"
  "souvenir S UW2 V AH0 N IH1 R\n"
  "sovereign S AA1 V R AH0 N\n"
  "sovereignty S AA1 V R AH0 N T IY0\n"
  "soviet S OW1 V IY0 AH0 T\n"
  "soviets S OW1 V IY0 EH2 T S\n"
  "spa S P AA1\n"
  "spacecraft S P EY1 S K R AE2 F T\n"
  "spaceship S P EY1 S SH IH2 P\n"
  "spacex S P EY1 S AH0 K S\n"
  "spaghetti S P AH0 G EH1 T IY0\n"
  "spaniards S P AE1 N Y ER0 D Z\n"
  "sparrow S P EH1 R OW0\n"
  "spartan S P AA1 R T AH0 N\n"
  "spear S P IH1 R\n"
  "spears S P IH1 R Z\n"
  "specialist S P EH1 SH AH0 L AH0 S T\n"
  "specialists S P EH1 SH AH0 L AH0 S T S\n"
  "specialization S P EH2 SH AH0 L AH0 Z EY1 SH AH0 N\n"
  "specialize S P EH1 SH AH0 L AY2 Z\n"
  "specialized S P EH1 SH AH0 L AY2 Z D\n"
  "specializes S P EH1 SH AH0 L AY2 Z AH0 Z\n"
  "specializing S P EH1 SH AH0 L AY2 Z IH0 NG\n"
  "specialties S P EH1 SH AH0 L T IY0 Z\n"
  "specialty S P EH1 SH AH0 L T IY0\n"
  "species S P IY1 SH IY0 Z\n"
  "specific S P AH0 S IH1 F IH0 K\n"
  "specifically S P AH0 S IH1 F IH0 K L IY0\n"
  "specifications S P EH2 S AH0 F AH0 K EY1 SH AH0 N Z\n"
  "specifics S P IH0 S IH1 F IH0 K S\n"
  "specified S P EH1 S AH0 F AY2 D\n"
  "specify S P EH1 S AH0 F AY2\n"
  "specimen S P EH1 S AH0 M AH0 N\n"
  "specimens S P EH1 S AH0 M AH0 N Z\n"
  "spectacle S P EH1 K T AH0 K AH0 L\n"
  "spectacular S P EH0 K T AE1 K Y AH0 L ER0\n"
  "spectator S P EH1 K T EY0 T ER0\n"
  "spectators S P EH1 K T EY0 T ER0 Z\n"
  "spectra S P EH1 K T R AH0\n"
  "spectroscopy S P EH0 K T R AA1 S K AH0 P IY0\n"
  "speculate S P EH1 K Y AH0 L EY2 T\n"
  "speculated S P EH1 K Y AH0 L EY2 T IH0 D\n"
  "speculation S P EH2 K Y AH0 L EY1 SH AH0 N\n"
  "speculative S P EH1 K Y AH0 L AH0 T IH0 V\n"
  "speechless S P IY1 CH L AH0 S\n"
  "sphere S F IH1 R\n"
  "spheres S F IH1 R Z\n"
  "spinach S P IH1 N AH0 CH\n"
  "spinal S P AY1 N AH0 L\n"
  "spirit S P IH1 R AH0 T\n"
  "spirits S P IH1 R IH0 T S\n"
  "spirituality S P IH2 R IH0 CH UW2 AE1 L AH0 T IY2\n"
  "spokane S P OW0 K AE1 N\n"
  "spoken S P OW1 K AH0 N\n"
  "spokesman S P OW1 K S M AH0 N\n"
  "spokesperson S P OW1 K S P ER0 S AH0 N\n"
  "sponge S P AH1 N JH\n"
  "sponsor S P AA1 N S ER0\n"
  "sponsored S P AA1 N S ER0 D\n"
  "sponsoring S P AA1 N S ER0 IH0 NG\n"
  "sponsors S P AA1 N S ER0 Z\n"
  "sponsorship S P AA1 N S ER0 SH IH2 P\n"
  "spontaneous S P AA0 N T EY1 N IY0 AH0 S\n"
  "spontaneously S P AA0 N T EY1 N IY0 AH0 S L IY0\n"
  "spooky S P UW1 K IY0\n"
  "sporadic S P ER0 AE1 D IH0 K\n"
  "spotify S P AO1 T AH0 F AY2\n"
  "spotted S P AA1 T IH0 D\n"
  "spouse S P AW1 S\n"
  "spouses S P AW1 S IH0 Z\n"
  "sprayed S P R EY1 D\n"
  "springer S P R IH1 NG ER0\n"
  "sql EH2 S K Y UW2 EH1 L\n"
  "squad S K W AA1 D\n"
  "squadron S K W AA1 D R AH0 N\n"
  "squads S K W AA1 D Z\n"
  "square S K W EH1 R\n"
  "squared S K W EH1 R D\n"
  "squares S K W EH1 R Z\n"
  "squash S K W AA1 SH\n"
  "squat S K W AA1 T\n"
  "squats S K W AA1 T S\n"
  "squelch S K W EH1 L CH\n"
  "squirrel S K W ER1 AH0 L\n"
  "squirrels S K W ER1 AH0 L Z\n"
  "sr S IY1 N Y ER0\n"
  "sri SH R IY1\n"
  "ss EH1 S EH1 S\n"
  "st S T R IY1 T\n"
  "sta S T AH1\n"
  "stability S T AH0 B IH1 L IH0 T IY0\n"
  "stabilization S T EY2 B AH0 L AH0 Z EY1 SH AH0 N\n"
  "stabilize S T EY1 B AH0 L AY2 Z\n"
  "stabilized S T EY1 B AH0 L AY2 Z D\n"
  "stacey S T EY1 S IY0\n"
  "stadium S T EY1 D IY0 AH0 M\n"
  "stadiums S T EY1 D IY0 AH0 M Z\n"
  "stafford S T AE1 F ER0 D\n"
  "staffordshire S T AE1 F ER0 D SH ER0\n"
  "staggering S T AE1 G ER0 IH2 NG\n"
  "stagnant S T AE1 G N AH0 N T\n"
  "stainless S T EY1 N L AH0 S\n"
  "stakeholders S T EY1 K HH OW2 L D ER0 Z\n"
  "stalin S T AA1 L AH0 N\n"
  "stamford S T AE1 M F ER0 D\n"
  "stamina S T AE1 M AH0 N AH0\n"
  "stand S T AE1 N D\n"
  "standalone S T AE1 N D AH0 L OW2 N\n"
  "standard S T AE1 N D ER0 D\n"
  "standardized S T AE1 N D ER0 D AY2 Z D\n"
  "standards S T AE1 N D ER0 D Z\n"
  "standby S T AE1 N D B AY1\n"
  "stanford S T AE1 N F ER0 D\n"
  "staple S T EY1 P AH0 L\n"
  "staples S T EY1 P AH0 L Z\n"
  "starbucks S T AA1 R B AH2 K S\n"
  "starr S T AA1 R\n"
  "starred S T AA1 R D\n"
  "starring S T AA1 R IH0 NG\n"
  "startling S T AA1 R T L IH0 NG\n"
  "startup S T AA1 R T AH2 P\n"
  "startups S T AA1 R T AH2 P S\n"
  "statement S T EY1 T M AH0 N T\n"
  "statements S T EY1 T M AH0 N T S\n"
  "staten S T AE1 T AH0 N\n"
  "statesman S T EY1 T S M AH0 N\n"
  "statewide S T EY1 T W AY2 D\n"
  "station S T EY1 SH AH0 N\n"
  "stationary S T EY1 SH AH0 N EH2 R IY0\n"
  "stationed S T EY1 SH AH0 N D\n"
  "stationery S T EY1 SH AH0 N EH2 R IY0\n"
  "statistic S T AH0 T IH1 S T IH0 K\n"
  "statistical S T AH0 T IH1 S T IH0 K AH0 L\n"
  "statistically S T AH0 T IH1 S T IH0 K AH0 L IY0\n"
  "statistics S T AH0 T IH1 S T IH0 K S\n"
  "statue S T AE1 CH UW2\n"
  "statues S T AE1 CH UW2 Z\n"
  "statute S T AE1 CH UW0 T\n"
  "statutes S T AE1 CH UW0 T S\n"
  "statutory S T AE1 CH AH0 T AO2 R IY0\n"
  "stayed S T EY1 D\n"
  "stays S T EY1 Z\n"
  "steadily S T EH1 D AH0 L IY0\n"
  "steak S T EY1 K\n"
  "steaks S T EY1 K S\n"
  "stealth S T EH1 L TH\n"
  "steer S T IH1 R\n"
  "steering S T IH1 R IH0 NG\n"
  "stefan S T EH1 F AA0 N\n"
  "stein S T AY1 N\n"
  "stella S T EH1 L AH0\n"
  "stephanie S T EH1 F AH0 N IY0\n"
  "stephen S T IY1 V AH0 N\n"
  "stephens S T IY1 V AH0 N Z\n"
  "stephenson S T IY1 V AH0 N S AH0 N\n"
  "stereotype S T EH1 R IY0 AH0 T AY2 P\n"
  "stereotypes S T EH1 R IY0 AH0 T AY2 P S\n"
  "sterile S T EH1 R AH0 L\n"
  "sterling S T ER1 L IH0 NG\n"
  "steroid S T ER0 OY1 D\n"
  "steven S T IY1 V AH0 N\n"
  "stevens S T IY1 V AH0 N Z\n"
  "stevenson S T IY1 V AH0 N S AH0 N\n"
  "stevie S T IY1 V IY0\n"
  "steward S T UW1 ER0 D\n"
  "stewart S T UW1 ER0 T\n"
  "stigma S T IH1 G M AH0\n"
  "stimulate S T IH1 M Y AH0 L EY2 T\n"
  "stimulated S T IH1 M Y AH0 L EY2 T IH0 D\n"
  "stimulating S T IH1 M Y AH0 L EY2 T IH0 NG\n"
  "stimulation S T IH2 M Y AH0 L EY1 SH AH0 N\n"
  "stimuli S T IH1 M Y AH0 L AY2\n"
  "stimulus S T IH1 M Y AH0 L AH0 S\n"
  "stirling S T ER1 L IH0 NG\n"
  "stockholm S T AA1 K HH OW2 L M\n"
  "stolen S T OW1 L AH0 N\n"
  "stomach S T AH1 M AH0 K\n"
  "stony S T OW1 N IY0\n"
  "stories S T AO1 R IY0 Z\n"
  "storyline S T AO1 R IY0 L AY2 N\n"
  "storytelling S T AO1 R IY0 T EH2 L IH0 NG\n"
  "stove S T OW1 V\n"
  "straighten S T R EY1 T AH0 N\n"
  "straightforward S T R EY1 T F AO1 R W ER0 D\n"
  "strangest S T R EY1 N JH IH0 S T\n"
  "strata S T R AE1 T AH0\n"
  "strategic S T R AH0 T IY1 JH IH0 K\n"
  "strategically S T R AH0 T IY1 JH IH0 K L IY0\n"
  "strategies S T R AE1 T AH0 JH IY0 Z\n"
  "strategist S T R AE1 T IH0 JH IH0 S T\n"
  "strategy S T R AE1 T AH0 JH IY0\n"
  "stratford S T R AE1 T F ER0 D\n"
  "strauss S T R AW1 S\n"
  "strawberries S T R AO1 B EH2 R IY0 Z\n"
  "strawberry S T R AO1 B EH2 R IY0\n"
  "streamlined S T R IY1 M L AY2 N D\n"
  "strengthen S T R EH1 NG TH AH0 N\n"
  "strengthened S T R EH1 NG TH AH0 N D\n"
  "strengthening S T R EH1 NG TH AH0 N IH0 NG\n"
  "strengthens S T R EH1 NG TH AH0 N Z\n"
  "stressful S T R EH1 S F AH0 L\n"
  "stricken S T R IH1 K AH0 N\n"
  "stringent S T R IH1 N JH AH0 N T\n"
  "stroke S T R OW1 K\n"
  "stroll S T R OW1 L\n"
  "strongest S T R AO1 NG G AH0 S T\n"
  "stuart S T UW1 ER0 T\n"
  "stubborn S T AH1 B ER0 N\n"
  "studded S T AH1 D IH0 D\n"
  "student S T UW1 D AH0 N T\n"
  "students S T UW1 D AH0 N T S\n"
  "studied S T AH1 D IY0 D\n"
  "studies S T AH1 D IY0 Z\n"
  "studio S T UW1 D IY0 OW2\n"
  "studios S T UW1 D IY0 OW2 Z\n"
  "sturgeon S T ER1 JH AH0 N\n"
  "style S T AY1 L\n"
  "styled S T AY1 L D\n"
  "styles S T AY1 L Z\n"
  "suarez S W AA0 R EH1 Z\n"
  "subaru S UW1 B ER0 UW0\n"
  "subconscious S AH0 B K AA1 N SH AH0 S\n"
  "subdivision S AH1 B D IH0 V IH2 ZH AH0 N\n"
  "subdued S AH0 B D UW1 D\n"
  "subject S AH0 B JH EH1 K T\n"
  "subjected S AH0 B JH EH1 K T IH0 D\n"
  "subjective S AH0 B JH EH1 K T IH0 V\n"
  "subjects S AH1 B JH IH0 K T S\n"
  "sublime S AH0 B L AY1 M\n"
  "submarine S AH1 B M ER0 IY2 N\n"
  "submarines S AH1 B M ER0 IY2 N Z\n"
  "submerged S AH0 B M ER1 JH D\n"
  "submission S AH0 B M IH1 SH AH0 N\n"
  "submissions S AH0 B M IH1 SH AH0 N Z\n"
  "submissive S AH0 B M IH1 S IH0 V\n"
  "submit S AH0 B M IH1 T\n"
  "submitted S AH0 B M IH1 T IH0 D\n"
  "submitting S AH0 B M IH1 T IH0 NG\n"
  "subordinate S AH0 B AO1 R D AH0 N EY2 T\n"
  "subpoena S AH0 P IY1 N AH0\n"
  "subscribe S AH0 B S K R AY1 B\n"
  "subscribed S AH0 B S K R AY1 B D\n"
  "subscriber S AH0 B S K R AY1 B ER0\n"
  "subscribers S AH0 B S K R AY1 B ER0 Z\n"
  "subscription S AH0 B S K R IH1 P SH AH0 N\n"
  "subscriptions S AH0 B S K R IH1 P SH AH0 N Z\n"
  "subsequent S AH1 B S AH0 K W AH0 N T\n"
  "subsequently S AH1 B S AH0 K W AH0 N T L IY0\n"
  "subsidiaries S AH0 B S IH1 D IY0 EH2 R IY0 Z\n"
  "subsidiary S AH0 B S IH1 D IY0 EH2 R IY0\n"
  "subsidies S AH1 B S AH0 D IY0 Z\n"
  "substance S AH1 B S T AH0 N S\n"
  "substances S AH1 B S T AH0 N S AH0 Z\n"
  "substantial S AH0 B S T AE1 N SH AH0 L\n"
  "substantially S AH0 B S T AE1 N SH AH0 L IY0\n"
  "substantive S AH1 B S T AH0 N T IH0 V\n"
  "substitute S AH1 B S T AH0 T UW2 T\n"
  "substituted S AH1 B S T AH0 T UW2 T IH0 D\n"
  "substitutes S AH1 B S T AH0 T UW2 T S\n"
  "substitution S AH2 B S T IH0 T UW1 SH AH0 N\n"
  "subtitles S AH1 B T AY2 T AH0 L Z\n"
  "subtle S AH1 T AH0 L\n"
  "subtly S AH1 T AH0 L IY0\n"
  "suburb S AH1 B ER0 B\n"
  "suburban S AH0 B ER1 B AH0 N\n"
  "suburbs S AH1 B ER0 B Z\n"
  "succeed S AH0 K S IY1 D\n"
  "succeeded S AH0 K S IY1 D IH0 D\n"
  "succeeding S AH0 K S IY1 D IH0 NG\n"
  "succeeds S AH0 K S IY1 D Z\n"
  "success S AH0 K S EH1 S\n"
  "successes S AH0 K S EH1 S AH0 Z\n"
  "successful S AH0 K S EH1 S F AH0 L\n"
  "successfully S AH0 K S EH1 S F AH0 L IY0\n"
  "succession S AH0 K S EH1 SH AH0 N\n"
  "successive S AH0 K S EH1 S IH0 V\n"
  "successor S AH0 K S EH1 S ER0\n"
  "successors S AH0 K S EH1 S ER0 Z\n"
  "sudanese S UW2 D AH0 N IY1 Z\n"
  "sudden S AH1 D AH0 N\n"
  "suddenly S AH1 D AH0 N L IY0\n"
  "suede S W EY1 D\n"
  "suffered S AH1 F ER0 D\n"
  "suffering S AH1 F ER0 IH0 NG\n"
  "suffice S AH0 F AY1 S\n"
  "sufficient S AH0 F IH1 SH AH0 N T\n"
  "sufficiently S AH0 F IH1 SH AH0 N T L IY0\n"
  "suffolk S AH1 F AH0 K\n"
  "sugar SH UH1 G ER0\n"
  "sugars SH UH1 G ER0 Z\n"
  "suggest S AH0 JH EH1 S T\n"
  "suggested S AH0 JH EH1 S T IH0 D\n"
  "suggesting S AH0 JH EH1 S T IH0 NG\n"
  "suggestion S AH0 JH EH1 S CH AH0 N\n"
  "suggestions S AH0 JH EH1 S CH AH0 N Z\n"
  "suggests S AH0 JH EH1 S T S\n"
  "suicidal S UW2 AH0 S AY1 D AH0 L\n"
  "suicides S UW1 AH0 S AY2 D Z\n"
  "suit S UW1 T\n"
  "suitable S UW1 T AH0 B AH0 L\n"
  "suitcase S UW1 T K EY2 S\n"
  "suite S W IY1 T\n"
  "suited S UW1 T IH0 D\n"
  "suites S W IY1 T S\n"
  "suits S UW1 T S\n"
  "sullivan S AH1 L AH0 V AH0 N\n"
  "sultan S AH1 L T AH0 N\n"
  "summaries S AH1 M ER0 IY0 Z\n"
  "summarized S AH1 M ER0 AY2 Z D\n"
  "summary S AH1 M ER0 IY0\n"
  "summertime S AH1 M ER0 T AY2 M\n"
  "summoned S AH1 M AH0 N D\n"
  "summons S AH1 M AH0 N Z\n"
  "sundays S AH1 N D EY2 Z\n"
  "sunderland S AH1 N D ER0 L AH0 N D\n"
  "sunflower S AH1 N F L AW2 ER0\n"
  "sunglasses S AH1 N G L AE2 S IH0 Z\n"
  "sunken S AH1 NG K AH0 N\n"
  "sunni S UW1 N IY0\n"
  "sunshine S AH1 N SH AY2 N\n"
  "superb S UH0 P ER1 B\n"
  "superhero S UW2 P ER0 HH IY1 R OW0\n"
  "superheroes S UW2 P ER0 HH IY1 R OW0 Z\n"
  "superintendent S UW2 P ER0 AH0 N T EH1 N D AH0 N T\n"
  "superior S UW0 P IH1 R IY0 ER0\n"
  "superiority S UW2 P IH0 R IY0 AO1 R IH0 T IY0\n"
  "superiors S UW0 P IH1 R IY0 ER0 Z\n"
  "supermarket S UW1 P ER0 M AA2 R K IH0 T\n"
  "supermarkets S UW1 P ER0 M AA2 R K IH0 T S\n"
  "superstar S UW2 P ER0 S T AA1 R\n"
  "supervised S UW1 P ER0 V AY2 Z D\n"
  "supervision S UW2 P ER0 V IH1 ZH AH0 N\n"
  "supervisor S UW1 P ER0 V AY2 Z ER0\n"
  "supervisors S UW2 P ER0 V AY1 Z ER0 Z\n"
  "supervisory S UW2 P ER0 V AY1 Z ER0 IY0\n"
  "supplement S AH1 P L AH0 M AH0 N T\n"
  "supplemental S AH2 P L AH0 M EH1 N T AH0 L\n"
  "supplementary S AH2 P L AH0 M EH1 N T ER0 IY0\n"
  "supplemented S AH2 P L AH0 M EH2 N T IH0 D\n"
  "supplements S AH1 P L AH0 M AH0 N T S\n"
  "supplied S AH0 P L AY1 D\n"
  "supplier S AH0 P L AY1 ER0\n"
  "suppliers S AH0 P L AY1 ER0 Z\n"
  "supplies S AH0 P L AY1 Z\n"
  "supply S AH0 P L AY1\n"
  "supplying S AH0 P L AY1 IH0 NG\n"
  "support S AH0 P AO1 R T\n"
  "supported S AH0 P AO1 R T IH0 D\n"
  "supporter S AH0 P AO1 R T ER0\n"
  "supporters S AH0 P AO1 R T ER0 Z\n"
  "supporting S AH0 P AO1 R T IH0 NG\n"
  "supportive S AH0 P AO1 R T IH0 V\n"
  "supports S AH0 P AO1 R T S\n"
  "suppose S AH0 P OW1 Z\n"
  "supposed S AH0 P OW1 Z D\n"
  "supposedly S AH0 P OW1 Z AH0 D L IY0\n"
  "suppress S AH0 P R EH1 S\n"
  "suppressed S AH0 P R EH1 S T\n"
  "suppressing S AH0 P R EH1 S IH0 NG\n"
  "suppression S AH0 P R EH1 SH AH0 N\n"
  "supremacist S UW0 P R EH1 M AH0 S IH0 S T\n"
  "supremacy S AH0 P R EH1 M AH0 S IY0\n"
  "supreme S AH0 P R IY1 M\n"
  "sure SH UH1 R\n"
  "surely SH UH1 R L IY0\n"
  "surface S ER1 F AH0 S\n"
  "surfaced S ER1 F IH0 S T\n"
  "surfaces S ER1 F AH0 S AH0 Z\n"
  "surgeon S ER1 JH AH0 N\n"
  "surgeons S ER1 JH AH0 N Z\n"
  "surgeries S ER1 JH ER0 IY0 Z\n"
  "surpass S ER0 P AE1 S\n"
  "surpassed S ER0 P AE1 S T\n"
  "surprise S ER0 P R AY1 Z\n"
  "surprised S ER0 P R AY1 Z D\n"
  "surprises S ER0 P R AY1 Z IH0 Z\n"
  "surprising S ER0 P R AY1 Z IH0 NG\n"
  "surprisingly S ER0 P R AY1 Z IH0 NG L IY0\n"
  "surreal S ER0 IY1 L\n"
  "surrender S ER0 EH1 N D ER0\n"
  "surrendered S ER0 EH1 N D ER0 D\n"
  "surrogate S ER1 AH0 G AH0 T\n"
  "surround S ER0 AW1 N D\n"
  "surrounded S ER0 AW1 N D IH0 D\n"
  "surrounding S ER0 AW1 N D IH0 NG\n"
  "surroundings S ER0 AW1 N D IH0 NG Z\n"
  "surrounds S ER0 AW1 N D Z\n"
  "surveillance S ER0 V EY1 L AH0 N S\n"
  "survey S ER0 V EY1\n"
  "surveyed S ER0 V EY1 D\n"
  "surveying S ER0 V EY1 IH0 NG\n"
  "surveyor S ER0 V EY1 ER0\n"
  "surveys S ER0 V EY1 Z\n"
  "survival S ER0 V AY1 V AH0 L\n"
  "survive S ER0 V AY1 V\n"
  "survived S ER0 V AY1 V D\n"
  "survives S ER0 V AY1 V Z\n"
  "surviving S ER0 V AY1 V IH0 NG\n"
  "survivor S ER0 V AY1 V ER0\n"
  "survivors S ER0 V AY1 V ER0 Z\n"
  "susan S UW1 Z AH0 N\n"
  "susceptible S AH0 S EH1 P T AH0 B AH0 L\n"
  "sushi S UW1 SH IY0\n"
  "suspected S AH0 S P EH1 K T IH0 D\n"
  "suspend S AH0 S P EH1 N D\n"
  "suspended S AH0 S P EH1 N D IH0 D\n"
  "suspense S AH0 S P EH1 N S\n"
  "suspension S AH0 S P EH1 N SH AH0 N\n"
  "suspicion S AH0 S P IH1 SH AH0 N\n"
  "suspicions S AH0 S P IH1 SH AH0 N Z\n"
  "suspicious S AH0 S P IH1 SH AH0 S\n"
  "sussex S AH1 S IH0 K S\n"
  "sustain S AH0 S T EY1 N\n"
  "sustainability S AH0 S T EY2 N AH0 B IH1 L IH0 T IY0\n"
  "sustainable S AH0 S T EY1 N AH0 B AH0 L\n"
  "sustained S AH0 S T EY1 N D\n"
  "sustaining S AH0 S T EY1 N IH0 NG\n"
  "sutherland S AH1 DH ER0 L AH0 N D\n"
  "suv EH2 S Y UW2 V IY1\n"
  "suzuki S AH0 Z UW1 K IY0\n"
  "swallowed S W AA1 L OW0 D\n"
  "swallowing S W AA1 L OW0 IH0 NG\n"
  "swamp S W AA1 M P\n"
  "swan S W AA1 N\n"
  "swans S W AA1 N Z\n"
  "swap S W AA1 P\n"
  "swapped S W AA1 P T\n"
  "swapping S W AA1 P IH0 NG\n"
  "swear S W EH1 R\n"
  "swearing S W EH1 R IH0 NG\n"
  "sweat S W EH1 T\n"
  "sweater S W EH1 T ER0\n"
  "sweaters S W EH1 T ER0 Z\n"
  "sweating S W EH1 T IH0 NG\n"
  "sweaty S W EH1 T IY0\n"
  "sweden S W IY1 D AH0 N\n"
  "swedish S W IY1 D IH0 SH\n"
  "sweetest S W IY1 T AH0 S T\n"
  "sweetheart S W IY1 T HH AA2 R T\n"
  "sweetness S W IY1 T N AH0 S\n"
  "swimsuit S W IH1 M S UW2 T\n"
  "swinging S W IH1 NG IH0 NG\n"
  "switzerland S W IH1 T S ER0 L AH0 N D\n"
  "swollen S W OW1 L AH0 N\n"
  "sword S AO1 R D\n"
  "swords S AO1 R D Z\n"
  "sworn S W AO1 R N\n"
  "sykes S AY1 K S\n"
  "syllable S IH1 L AH0 B AH0 L\n"
  "syllabus S IH1 L AH0 B AH0 S\n"
  "sylvia S IH1 L V IY0 AH0\n"
  "symbol S IH1 M B AH0 L\n"
  "symbolism S IH1 M B AH0 L IH2 Z AH0 M\n"
  "symbols S IH1 M B AH0 L Z\n"
  "symmetrical S AH0 M EH1 T R IH0 K AH0 L\n"
  "symmetry S IH1 M AH0 T R IY0\n"
  "sympathetic S IH2 M P AH0 TH EH1 T IH0 K\n"
  "sympathy S IH1 M P AH0 TH IY0\n"
  "symposium S IH0 M P OW1 Z IY0 AH0 M\n"
  "symptom S IH1 M P T AH0 M\n"
  "symptoms S IH1 M P T AH0 M Z\n"
  "synagogue S IH1 N AH0 G AO2 G\n"
  "sync S IH1 NG K\n"
  "syndicate S IH1 N D IH0 K AH0 T\n"
  "synod S IH1 N AH0 D\n"
  "synonymous S AH0 N AA1 N AH0 M AH0 S\n"
  "synopsis S IH0 N AA1 P S IH0 S\n"
  "synthesis S IH1 N TH AH0 S AH0 S\n"
  "syracuse S IH1 R AH0 K Y UW2 Z\n"
  "syria S IH1 R IY0 AH0\n"
  "syrian S IH1 R IY0 AH0 N\n"
  "syringe S ER0 IH1 N JH\n"
  "syrup S ER1 AH0 P\n"
  "system S IH1 S T AH0 M\n"
  "systematic S IH2 S T AH0 M AE1 T IH0 K\n"
  "systematically S IH2 S T AH0 M AE1 T IH0 K L IY0\n"
  "systems S IH1 S T AH0 M Z\n"
  "t T IY1\n"
  "ta T AA1\n"
  "tablet T AE1 B L AH0 T\n"
  "tablets T AE1 B L AH0 T S\n"
  "taco T AA1 K OW0\n"
  "tacoma T AH0 K OW1 M AA0\n"
  "tacos T AA1 K OW0 Z\n"
  "tae T EY1\n"
  "tai T AY1\n"
  "tailored T EY1 L ER0 D\n"
  "taipei T AY1 P EY2\n"
  "taiwan T AY1 W AA1 N\n"
  "taiwanese T AY1 W AA0 N IY1 Z\n"
  "taj T AA1 ZH\n"
  "takeaway T EY1 K AH0 W EY2\n"
  "taken T EY1 K AH0 N\n"
  "takeoff T EY1 K AO2 F\n"
  "takeover T EY1 K OW2 V ER0\n"
  "tal T AA1 L\n"
  "talbot T AE1 L B AH0 T\n"
  "talent T AE1 L AH0 N T\n"
  "talented T AE1 L AH0 N T IH0 D\n"
  "talents T AE1 L AH0 N T S\n"
  "talkin T AA1 K AH0 N\n"
  "tallest T AO1 L IH0 S T\n"
  "tally T AE1 L IY0\n"
  "tampa T AE1 M P AH0\n"
  "tanaka T AA0 N AA1 K AH0\n"
  "tandem T AE1 N D AH0 M\n"
  "tangible T AE1 N JH AH0 B AH0 L\n"
  "tango T AE1 NG G OW0\n"
  "tanya T AA1 N Y AH0\n"
  "tanzania T AE0 N Z EY1 N IY0 AH0\n"
  "tao T AW1\n"
  "tara T EH1 R AH0\n"
  "target T AA1 R G AH0 T\n"
  "targeted T AA1 R G AH0 T IH0 D\n"
  "targeting T AA1 R G AH0 T IH0 NG\n"
  "targets T AA1 R G AH0 T S\n"
  "tariff T EH1 R AH0 F\n"
  "tariffs T EH1 R AH0 F S\n"
  "tasmania T AE2 Z M EY1 N IY0 AH0\n"
  "taste T EY1 S T\n"
  "tasted T EY1 S T IH0 D\n"
  "tastes T EY1 S T S\n"
  "tasting T EY1 S T IH0 NG\n"
  "tasty T EY1 S T IY0\n"
  "tata T AA1 T AA0\n"
  "tattoos T AE2 T UW1 Z\n"
  "tatum T EY1 T AH0 M\n"
  "taxed T AE1 K S T\n"
  "taxes T AE1 K S AH0 Z\n"
  "taxi T AE1 K S IY0\n"
  "taxing T AE1 K S IH0 NG\n"
  "taxis T AE1 K S IY0 Z\n"
  "tb T IY1 B IY1\n"
  "teammates T IY1 M M EY2 T S\n"
  "teamwork T IY1 M W ER2 K\n"
  "tear T EH1 R\n"
  "tearing T EH1 R IH0 NG\n"
  "tears T EH1 R Z\n"
  "technician T EH0 K N IH1 SH AH0 N\n"
  "technicians T EH0 K N IH1 SH AH0 N Z\n"
  "technological T EH2 K N AH0 L AA1 JH IH0 K AH0 L\n"
  "technologies T EH0 K N AA1 L AH0 JH IY0 Z\n"
  "technology T EH0 K N AA1 L AH0 JH IY0\n"
  "tedious T IY1 D IY0 AH0 S\n"
  "tee T IY1\n"
  "teenage T IY1 N EY2 JH\n"
  "teenager T IY1 N EY2 JH ER0\n"
  "teenagers T IY1 N EY2 JH ER0 Z\n"
  "tehran T EY2 R AA1 N\n"
  "telecom T EH1 L AH0 K AA0 M\n"
  "telecommunications T EH2 L AH0 K AH0 M Y UW2 N AH0 K EY1 SH AH0 N Z\n"
  "telegram T EH1 L AH0 G R AE2 M\n"
  "telegraph T EH1 L AH0 G R AE2 F\n"
  "telephone T EH1 L AH0 F OW2 N\n"
  "telescope T EH1 L AH0 S K OW2 P\n"
  "televised T EH1 L AH0 V AY2 Z D\n"
  "television T EH1 L AH0 V IH2 ZH AH0 N\n"
  "temperament T EH1 M P R AH0 M AH0 N T\n"
  "temperate T EH1 M P R AH0 T\n"
  "temperature T EH1 M P R AH0 CH ER0\n"
  "temperatures T EH1 M P R AH0 CH ER0 Z\n"
  "tempered T EH1 M P ER0 D\n"
  "tempest T EH1 M P AH0 S T\n"
  "templates T EH1 M P L AH0 T S\n"
  "temporal T EH1 M P ER0 AH0 L\n"
  "temporarily T EH2 M P ER0 EH1 R AH0 L IY0\n"
  "temporary T EH1 M P ER0 EH2 R IY0\n"
  "temptation T EH0 M T EY1 SH AH0 N\n"
  "ten T EH1 N\n"
  "tenant T EH1 N AH0 N T\n"
  "tenants T EH1 N AH0 N T S\n"
  "tendencies T EH1 N D AH0 N S IY0 Z\n"
  "tendency T EH1 N D AH0 N S IY0\n"
  "tennessee T EH2 N AH0 S IY1\n"
  "tensions T EH1 N CH AH0 N Z\n"
  "tentative T EH1 N T AH0 T IH0 V\n"
  "tenure T EH1 N Y ER0\n"
  "tequila T AH0 K IY1 L AH0\n"
  "teresa T ER0 IY1 S AH0\n"
  "terminal T ER1 M AH0 N AH0 L\n"
  "terminals T ER1 M AH0 N AH0 L Z\n"
  "terminate T ER1 M AH0 N EY2 T\n"
  "terminated T ER1 M AH0 N EY2 T IH0 D\n"
  "termination T ER0 M AH0 N EY1 SH AH0 N\n"
  "terminator T ER1 M AH0 N EY2 T ER0\n"
  "terminology T ER2 M IH0 N AA1 L AH0 JH IY0\n"
  "terra T EH1 R AA2\n"
  "terrace T EH1 R AH0 S\n"
  "terraces T EH1 R AH0 S AH0 Z\n"
  "terrain T ER0 EY1 N\n"
  "terrestrial T ER0 EH1 S T R IY0 AH0 L\n"
  "terrible T EH1 R AH0 B AH0 L\n"
  "terribly T EH1 R AH0 B L IY0\n"
  "terrific T ER0 IH1 F IH0 K\n"
  "terrified T EH1 R AH0 F AY2 D\n"
  "terrifying T EH1 R AH0 F AY2 IH0 NG\n"
  "territorial T EH2 R IH0 T AO1 R IY0 AH0 L\n"
  "territories T EH1 R AH0 T AO2 R IY0 Z\n"
  "territory T EH1 R IH0 T AO2 R IY0\n"
  "terror T EH1 R ER0\n"
  "terrorism T EH1 R ER0 IH2 Z AH0 M\n"
  "terrorist T EH1 R ER0 IH0 S T\n"
  "terrorists T EH1 R ER0 AH0 S T S\n"
  "terry T EH1 R IY0\n"
  "tertiary T ER1 SH ER0 IY0\n"
  "tesla T EH1 S L AH0\n"
  "test T EH1 S T\n"
  "testament T EH1 S T AH0 M AH0 N T\n"
  "testified T EH1 S T AH0 F AY2 D\n"
  "testify T EH1 S T AH0 F AY2\n"
  "testimony T EH1 S T AH0 M OW2 N IY0\n"
  "testing T EH1 S T IH0 NG\n"
  "texans T EH1 K S AH0 N Z\n"
  "texas T EH1 K S AH0 S\n"
  "textile T EH1 K S T AY2 L\n"
  "textiles T EH1 K S T AY2 L Z\n"
  "th T IY1 EY1 CH\n"
  "thai T AY1\n"
  "thailand T AY1 L AE2 N D\n"
  "thames T EH1 M Z\n"
  "thankful TH AE1 NG K F AH0 L\n"
  "thankfully TH AE1 NG K F AH0 L IY0\n"
  "thankyou TH AE1 NG K Y UW1\n"
  "theater TH IY1 AH0 T ER0\n"
  "theaters TH IY1 AH0 T ER0 Z\n"
  "theatre TH IY1 AH0 T ER0\n"
  "theatres TH IY1 AH0 T ER0 Z\n"
  "theatrical TH IY0 AE1 T R IH0 K AH0 L\n"
  "thee DH IY1\n"
  "thematic TH IY0 M AE1 T IH0 K\n"
  "themselves DH EH0 M S EH1 L V Z\n"
  "theodore TH IY1 AH0 D AO2 R\n"
  "theological TH IY2 AH0 L AA1 JH IH0 K AH0 L\n"
  "theology TH IY0 AA1 L AH0 JH IY0\n"
  "theorem TH IH1 R AH0 M\n"
  "theoretical TH IY2 ER0 EH1 T IH0 K AH0 L\n"
  "theoretically TH IY2 ER0 EH1 T IH0 K AH0 L IY0\n"
  "theories TH IH1 R IY0 Z\n"
  "theorists TH IY1 ER0 IH0 S T S\n"
  "theory TH IH1 R IY0\n"
  "therapeutic TH EH2 R AH0 P Y UW1 T IH0 K\n"
  "therapies TH EH1 R AH0 P IY0 Z\n"
  "therapist TH EH1 R AH0 P AH0 S T\n"
  "therapists TH EH1 R AH0 P IH0 S T S\n"
  "therapy TH EH1 R AH0 P IY0\n"
  "thereby DH EH1 R B AY1\n"
  "thereof DH EH2 R AH1 V\n"
  "theresa T ER0 IY1 S AH0\n"
  "thermal TH ER1 M AH0 L\n"
  "thesis TH IY1 S AH0 S\n"
  "thickness TH IH1 K N AH0 S\n"
  "thighs TH AY1 Z\n"
  "thine DH AY1 N\n"
  "thirteen TH ER1 T IY1 N\n"
  "thirty TH ER1 D IY2\n"
  "tho DH OW1\n"
  "thomas T AA1 M AH0 S\n"
  "thompson T AA1 M P S AH0 N\n"
  "thomson T AA1 M S AH0 N\n"
  "thou DH AW1\n"
  "thoughtful TH AO1 T F AH0 L\n"
  "thousand TH AW1 Z AH0 N D\n"
  "thousands TH AW1 Z AH0 N D Z\n"
  "threat TH R EH1 T\n"
  "threaten TH R EH1 T AH0 N\n"
  "threatened TH R EH1 T AH0 N D\n"
  "threatening TH R EH1 T AH0 N IH0 NG\n"
  "threatens TH R EH1 T AH0 N Z\n"
  "threats TH R EH1 T S\n"
  "three TH R IY1\n"
  "thumb TH AH1 M\n"
  "thumbs TH AH1 M Z\n"
  "thursday TH ER1 Z D EY2\n"
  "thursdays TH ER1 Z D EY0 Z\n"
  "thy DH AY1\n"
  "ti T IY1\n"
  "tibet T AH0 B EH1 T\n"
  "tibetan T IH0 B EH1 T AH0 N\n"
  "ticket T IH1 K AH0 T\n"
  "tickets T IH1 K AH0 T S\n"
  "tidal T AY1 D AH0 L\n"
  "tier T IY1 R\n"
  "tiers T IY1 R Z\n"
  "tiffany T IH1 F AH0 N IY0\n"
  "tiger T AY1 G ER0\n"
  "tigers T AY1 G ER0 Z\n"
  "tighten T AY1 T AH0 N\n"
  "tightened T AY1 T AH0 N D\n"
  "tightening T AY1 T AH0 N IH0 NG\n"
  "time T AY1 M\n"
  "timeless T AY1 M L AH0 S\n"
  "timeline T AY1 M L AY0 N\n"
  "timetable T AY1 M T EY2 B AH0 L\n"
  "timid T IH1 M IH0 D\n"
  "timor T IY0 M AO1 R\n"
  "timothy T IH1 M AH0 TH IY0\n"
  "tina T IY1 N AH0\n"
  "tinder T IH1 N D ER0\n"
  "tire T AY1 ER0\n"
  "tired T AY1 ER0 D\n"
  "tires T AY1 ER0 Z\n"
  "tissues T IH1 S Y UW2 Z\n"
  "titan T AY1 T AH0 N\n"
  "titanic T AY0 T AE1 N IH0 K\n"
  "titanium T AY0 T EY1 N IY0 AH0 M\n"
  "titans T AY1 T AH0 N Z\n"
  "title T AY1 T AH0 L\n"
  "titled T AY1 T AH0 L D\n"
  "titles T AY1 T AH0 L Z\n"
  "tito T IY1 T OW0\n"
  "titus T AY1 T AH0 S\n"
  "tlc T IY2 EH2 L S IY1\n"
  "tobacco T AH0 B AE1 K OW2\n"
  "tobago T AH0 B EY1 G OW0\n"
  "tobias T AH0 B AY1 AH0 S\n"
  "toby T OW1 B IY0\n"
  "today T AH0 D EY1\n"
  "toddler T AA1 D L ER0\n"
  "tofu T OW1 F UW0\n"
  "together T AH0 G EH1 DH ER0\n"
  "toilet T OY1 L AH0 T\n"
  "toilets T OY1 L AH0 T S\n"
  "token T OW1 K AH0 N\n"
  "tokens T OW1 K AH0 N Z\n"
  "tokyo T OW1 K IY0 OW2\n"
  "toledo T AH0 L IY1 D OW0\n"
  "tolerance T AA1 L ER0 AH0 N S\n"
  "tolerant T AA1 L ER0 AH0 N T\n"
  "toll T OW1 L\n"
  "tolls T OW1 L Z\n"
  "tomas T OW0 M AA1 S\n"
  "tomato T AH0 M EY1 T OW2\n"
  "tomatoes T AH0 M EY1 T OW0 Z\n"
  "tomb T UW1 M\n"
  "tombs T UW1 M Z\n"
  "tomorrow T AH0 M AA1 R OW2\n"
  "tone T OW1 N\n"
  "tongue T AH1 NG\n"
  "tongues T AH1 NG Z\n"
  "toni T OW1 N IY0\n"
  "tonic T AA1 N IH0 K\n"
  "tonight T AH0 N AY1 T\n"
  "tony T OW1 N IY0\n"
  "toothpaste T UW1 TH P EY2 S T\n"
  "topless T AA1 P L AH0 S\n"
  "topography T AH0 P AA1 G R AH0 F IY0\n"
  "torah T AO1 R AH0\n"
  "tories T AO1 R IY2 Z\n"
  "tornado T AO0 R N EY1 D OW2\n"
  "tornadoes T AO0 R N EY1 D OW0 Z\n"
  "toronto T ER0 AA1 N T OW0\n"
  "torpedo T AO0 R P IY1 D OW2\n"
  "torque T AO1 R K\n"
  "torrent T AO1 R AH0 N T\n"
  "torres T AO1 R EH2 Z\n"
  "tortoise T AO1 R T AH0 S\n"
  "tossed T AO1 S T\n"
  "tossing T AO1 S IH0 NG\n"
  "total T OW1 T AH0 L\n"
  "totaled T OW1 T AH0 L D\n"
  "totaling T OW1 T AH0 L IH0 NG\n"
  "totally T OW1 T AH0 L IY0\n"
  "totals T OW1 T AH0 L Z\n"
  "tottenham T AA1 T AH0 N AH0 M\n"
  "touch T AH1 CH\n"
  "touchdown T AH1 CH D AW2 N\n"
  "touchdowns T AH1 CH D AW2 N Z\n"
  "touched T AH1 CH T\n"
  "touches T AH1 CH AH0 Z\n"
  "touching T AH1 CH IH0 NG\n"
  "toughest T AH1 F AH0 S T\n"
  "toughness T AH1 F N AH0 S\n"
  "tour T UH1 R\n"
  "toured T UH1 R D\n"
  "touring T UH1 R IH0 NG\n"
  "tourism T UH1 R IH2 Z AH0 M\n"
  "tourist T UH1 R AH0 S T\n"
  "tourists T UH1 R AH0 S T S\n"
  "tournament T UH1 R N AH0 M AH0 N T\n"
  "tournaments T ER1 N AH0 M AH0 N T S\n"
  "toward T AH0 W AO1 R D\n"
  "towards T AH0 W AO1 R D Z\n"
  "towel T AW1 AH0 L\n"
  "towels T AW1 AH0 L Z\n"
  "tower T AW1 ER0\n"
  "towering T AW1 ER0 IH0 NG\n"
  "towers T AW1 ER0 Z\n"
  "town T AW1 N\n"
  "towns T AW1 N Z\n"
  "townsend T AW1 N Z AH0 N D\n"
  "township T AW1 N SH IH0 P\n"
  "toxicity T AA0 K S IH1 S AH0 T IY0\n"
  "toxin T AA1 K S AH0 N\n"
  "toxins T AA1 K S AH0 N Z\n"
  "toyota T OW0 Y OW1 T AH0\n"
  "toys T OY1 Z\n"
  "tracey T R EY1 S IY0\n"
  "trademark T R EY1 D M AA2 R K\n"
  "trademarks T R EY1 D M AA2 R K S\n"
  "traders T R EY1 D ER0 Z\n"
  "tradition T R AH0 D IH1 SH AH0 N\n"
  "traditional T R AH0 D IH1 SH AH0 N AH0 L\n"
  "traditionally T R AH0 D IH1 SH AH0 N AH0 L IY0\n"
  "traditions T R AH0 D IH1 SH AH0 N Z\n"
  "trafford T R AE1 F ER0 D\n"
  "tragedies T R AE1 JH AH0 D IY0 Z\n"
  "tragedy T R AE1 JH AH0 D IY0\n"
  "tragically T R AE1 JH IH0 K L IY0\n"
  "trainees T R EY1 N IY1 Z\n"
  "trajectory T R AH0 JH EH1 K T ER0 IY0\n"
  "transaction T R AE0 N Z AE1 K SH AH0 N\n"
  "transactions T R AE0 N Z AE1 K SH AH0 N Z\n"
  "transformation T R AE2 N S F ER0 M EY1 SH AH0 N\n"
  "transformations T R AE2 N S F ER0 M EY1 SH AH0 N Z\n"
  "transgender T R AE1 N Z JH EH1 N D ER0\n"
  "transient T R AE1 N ZH AH0 N T\n"
  "transit T R AE1 N Z IH0 T\n"
  "transition T R AE0 N Z IH1 SH AH0 N\n"
  "transitioning T R AE0 N Z IH1 SH AH0 N IH0 NG\n"
  "transitions T R AE0 N Z IH1 SH AH0 N Z\n"
  "translator T R AE0 N S L EY1 T ER0\n"
  "translators T R AE0 N S L EY1 T ER0 Z\n"
  "transmissions T R AE0 N Z M IH1 SH AH0 N Z\n"
  "transmit T R AE0 N Z M IH1 T\n"
  "transmitted T R AE0 N S M IH1 T IH0 D\n"
  "transmitting T R AE0 N S M IH1 T IH0 NG\n"
  "transparency T R AE0 N S P EH1 R AH0 N S IY0\n"
  "transparent T R AE0 N S P EH1 R AH0 N T\n"
  "transportation T R AE2 N S P ER0 T EY1 SH AH0 N\n"
  "transverse T R AE0 N Z V ER1 S\n"
  "trauma T R AO1 M AH0\n"
  "travel T R AE1 V AH0 L\n"
  "traveled T R AE1 V AH0 L D\n"
  "traveler T R AE1 V AH0 L ER0\n"
  "travelers T R AE1 V AH0 L ER0 Z\n"
  "traveling T R AE1 V AH0 L IH0 NG\n"
  "travelled T R AE1 V AH0 L D\n"
  "traveller T R AE1 V AH0 L ER0\n"
  "travellers T R AE1 V AH0 L ER0 Z\n"
  "travelling T R AE1 V AH0 L IH0 NG\n"
  "travels T R AE1 V AH0 L Z\n"
  "treacherous T R EH1 CH ER0 AH0 S\n"
  "treasury T R EH1 ZH ER0 IY0\n"
  "treaties T R IY1 T IY0 Z\n"
  "treatise T R IY1 T AH0 S\n"
  "treatment T R IY1 T M AH0 N T\n"
  "treatments T R IY1 T M AH0 N T S\n"
  "tremendous T R AH0 M EH1 N D AH0 S\n"
  "tremendously T R AH0 M EH1 N D AH0 S L IY0\n"
  "trey T R EY1\n"
  "tri T R AY1\n"
  "trial T R AY1 AH0 L\n"
  "trials T R AY1 AH0 L Z\n"
  "triangle T R AY1 AE2 NG G AH0 L\n"
  "triangles T R AY1 AE2 NG G AH0 L Z\n"
  "triangular T R AY0 AE1 NG G Y AH0 L ER0\n"
  "triathlon T R AY2 AE1 TH L AH0 N\n"
  "tribal T R AY1 B AH0 L\n"
  "tribunal T R AH0 B Y UW1 N AH0 L\n"
  "trident T R AY1 D AH0 N T\n"
  "triggered T R IH1 G ER0 D\n"
  "triggering T R IH1 G ER0 IH0 NG\n"
  "trillion T R IH1 L Y AH0 N\n"
  "trilogy T R IH1 L AH0 JH IY0\n"
  "trinity T R IH1 N AH0 T IY0\n"
  "trio T R IY1 OW2\n"
  "tripoli T R IH1 P AH0 L IY0\n"
  "triumph T R AY1 AH0 M F\n"
  "triumphant T R AY0 AH1 M F AH0 N T\n"
  "trivia T R IH1 V IY0 AH0\n"
  "trivial T R IH1 V IY0 AH0 L\n"
  "trojan T R OW1 JH AH0 N\n"
  "trojans T R OW1 JH AH0 N Z\n"
  "troll T R OW1 L\n"
  "trolling T R OW1 L IH0 NG\n"
  "trolls T R OW1 L Z\n"
  "trophies T R OW1 F IY0 Z\n"
  "trophy T R OW1 F IY0\n"
  "troublesome T R AH1 B AH0 L S AH0 M\n"
  "trough T R AO1 F\n"
  "trousers T R AW1 Z ER0 Z\n"
  "trudeau T R UW0 D OW1\n"
  "truly T R UW1 L IY0\n"
  "truman T R UW1 M AH0 N\n"
  "trumpet T R AH1 M P AH0 T\n"
  "trustees T R AH2 S T IY1 Z\n"
  "trustworthy T R AH1 S T W ER2 DH IY0\n"
  "truth T R UW1 TH\n"
  "truthful T R UW1 TH F AH0 L\n"
  "truths T R UW1 TH S\n"
  "ts T IY1 EH1 S\n"
  "tsunami T S UW0 N AA1 M IY0\n"
  "tuberculosis T AH0 B ER2 K Y AH0 L OW1 S IH0 S\n"
  "tucson T UW1 S AA2 N\n"
  "tuesday T UW1 Z D IY0\n"
  "tuesdays T UW1 Z D EY2 Z\n"
  "tuition T Y UW0 IH1 SH AH0 N\n"
  "tulsa T AH1 L S AH0\n"
  "tumblr T AH1 M B L ER0\n"
  "tuna T UW1 N AH0\n"
  "tunisia T UW2 N IY1 ZH AH0\n"
  "tunnel T AH1 N AH0 L\n"
  "tunnels T AH1 N AH0 L Z\n"
  "turbine T ER1 B AY0 N\n"
  "turbines T ER1 B AY0 N Z\n"
  "turbulence T ER1 B Y AH0 L AH0 N S\n"
  "turbulent T ER1 B Y AH0 L AH0 N T\n"
  "turin T Y UH1 R IH0 N\n"
  "turnaround T ER1 N ER0 AW2 N D\n"
  "turnbull T ER1 N B UH2 L\n"
  "turnover T ER1 N OW2 V ER0\n"
  "turnovers T ER1 N OW2 V ER0 Z\n"
  "turret T ER1 AH0 T\n"
  "tutorial T UW0 T AO1 R IY0 AH0 L\n"
  "tutorials T UW0 T AO1 R IY0 AH0 L Z\n"
  "tv T IY1 V IY1\n"
  "tvs T IY1 V IY1 Z\n"
  "twelve T W EH1 L V\n"
  "twenties T W EH1 N T IY0 Z\n"
  "twentieth T W EH1 N T IY0 AH0 TH\n"
  "twenty T W EH1 N T IY0\n"
  "two T UW1\n"
  "type T AY1 P\n"
  "typed T AY1 P T\n"
  "types T AY1 P S\n"
  "typewriter T AY1 P R AY2 T ER0\n"
  "typhoon T AY2 F UW1 N\n"
  "tyranny T IH1 R AH0 N IY0\n"
  "tyrant T AY1 R AH0 N T\n"
  "tyre T AY1 R\n"
  "tyres T AY1 ER0 Z\n"
  "ubuntu UW2 B UW1 T UW2\n"
  "ufo Y UW2 EH2 F OW1\n"
  "uganda Y UW0 G AE1 N D AA0\n"
  "ugh AH1 G\n"
  "ui Y UW1 AY1\n"
  "uk Y UW2 K EY1\n"
  "ukraine Y UW0 K R EY1 N\n"
  "ukrainian Y UW0 K R EY1 N IY0 AH0 N\n"
  "ultimate AH1 L T AH0 M AH0 T\n"
  "ultimately AH1 L T AH0 M AH0 T L IY0\n"
  "ultimatum AH2 L T AH0 M EY1 T AH0 M\n"
  "ultra AH1 L T R AH0\n"
  "ultrasound AH2 L T R AH0 S AW1 N D\n"
  "ultraviolet AH2 L T R AH0 V AY1 AH0 L IH0 T\n"
  "umbrella AH0 M B R EH1 L AH0\n"
  "umpire AH1 M P AY2 ER0\n"
  "una UW1 N AH0\n"
  "unable AH0 N EY1 B AH0 L\n"
  "unacceptable AH2 N AE0 K S EH1 P T AH0 B AH0 L\n"
  "unaffected AH2 N AH0 F EH1 K T IH0 D\n"
  "unanimous Y UW0 N AE1 N AH0 M AH0 S\n"
  "unanimously Y UW0 N AE1 N AH0 M AH0 S L IY0\n"
  "unanswered AH2 N AE1 N S ER0 D\n"
  "unattractive AH2 N AH0 T R AE1 K T IH0 V\n"
  "unauthorized AH0 N AO1 TH ER0 AY2 Z D\n"
  "unavailable AH2 N AH0 V EY1 L AH0 B AH0 L\n"
  "unavoidable AH2 N AH0 V OY1 D AH0 B AH0 L\n"
  "unaware AH2 N AH0 W EH1 R\n"
  "unbearable AH0 N B EH1 R AH0 B AH0 L\n"
  "unbeaten AH0 N B IY1 T AH0 N\n"
  "unbelievable AH2 N B AH0 L IY1 V AH0 B AH0 L\n"
  "unbelievably AH2 N B AH0 L IY1 V AH0 B L IY0\n"
  "unbiased AH2 N B AY1 AH0 S T\n"
  "unborn AH1 N B AO1 R N\n"
  "uncertain AH0 N S ER1 T AH0 N\n"
  "uncertainties AH0 N S ER1 T AH0 N T IY0 Z\n"
  "uncertainty AH0 N S ER1 T AH0 N T IY0\n"
  "uncle AH1 NG K AH0 L\n"
  "unclear AH0 N K L IH1 R\n"
  "uncles AH1 NG K AH0 L Z\n"
  "uncomfortable AH0 N K AH1 M F ER0 T AH0 B AH0 L\n"
  "uncommon AH0 N K AA1 M AH0 N\n"
  "unconditional AH2 N K AH0 N D IH1 SH AH0 N AH0 L\n"
  "unconstitutional AH2 N K AA2 N S T AH0 T UW1 SH AH0 N AH0 L\n"
  "unconventional AH2 N K AH0 N V EH1 N SH AH0 N AH0 L\n"
  "uncovered AH0 N K AH1 V ER0 D\n"
  "uncut AH2 N K AH1 T\n"
  "undefeated AH2 N D IH0 F IY1 T IH0 D\n"
  "undeniable AH2 N D IH0 N AY1 AH0 B AH0 L\n"
  "under AH1 N D ER0\n"
  "underage AH1 N D ER0 IH0 JH\n"
  "undercover AH2 N D ER0 K AH1 V ER0\n"
  "underdog AH1 N D ER0 D AO2 G\n"
  "underestimate AH1 N D ER0 EH1 S T AH0 M EY2 T\n"
  "underestimated AH1 N D ER0 EH1 S T AH0 M EY2 T IH0 D\n"
  "undergo AH2 N D ER0 G OW1\n"
  "undergoing AH2 N D ER0 G OW1 IH0 NG\n"
  "undergone AH2 N D ER0 G AO1 N\n"
  "undergraduate AH2 N D ER0 G R AE1 JH AH0 W AH0 T\n"
  "underground AH1 N D ER0 G R AW2 N D\n"
  "underlying AH2 N D ER0 L AY1 IH0 NG\n"
  "undermine AH1 N D ER0 M AY2 N\n"
  "undermined AH2 N D ER0 M AY1 N D\n"
  "undermining AH1 N D ER0 M AY2 N IH0 NG\n"
  "underneath AH2 N D ER0 N IY1 TH\n"
  "underrated AH2 N D ER0 R EY1 T IH0 D\n"
  "understand AH2 N D ER0 S T AE1 N D\n"
  "understandable AH2 N D ER0 S T AE1 N D AH0 B AH0 L\n"
  "understandably AH2 N D ER0 S T AE1 N D AH0 B L IY0\n"
  "understanding AH2 N D ER0 S T AE1 N D IH0 NG\n"
  "understands AH2 N D ER0 S T AE1 N D Z\n"
  "understatement AH1 N D ER0 S T EY2 T M AH0 N T\n"
  "understood AH2 N D ER0 S T UH1 D\n"
  "undertake AH1 N D ER0 T EY2 K\n"
  "undertaken AH1 N D ER0 T EY2 K AH0 N\n"
  "undertaking AH1 N D ER0 T EY2 K IH0 NG\n"
  "undertook AH2 N D ER0 T UH1 K\n"
  "underwater AH1 N D ER0 W AO2 T ER0\n"
  "underway AH2 N D ER0 W EY1\n"
  "underwear AH1 N D ER0 W EH2 R\n"
  "underwent AH2 N D ER0 W EH1 N T\n"
  "underwood AH1 N D ER0 W UH2 D\n"
  "underworld AH1 N D ER0 W ER2 L D\n"
  "undesirable AH2 N D IH0 Z AY1 R AH0 B AH0 L\n"
  "undisclosed AH2 N D IH0 S K L OW1 Z D\n"
  "undisputed AH2 N D IH0 S P Y UW1 T IH0 D\n"
  "undo AH0 N D UW1\n"
  "undocumented AH0 N D AA1 K Y AH0 M EH0 N T IH0 D\n"
  "undone AH0 N D AH1 N\n"
  "undoubtedly AH0 N D AW1 T IH0 D L IY0\n"
  "uneasy AH0 N IY1 Z IY0\n"
  "unemployed AH2 N EH0 M P L OY1 D\n"
  "unemployment AH2 N IH0 M P L OY1 M AH0 N T\n"
  "unequal AH0 N IY1 K W AH0 L\n"
  "unesco Y UW0 N EH1 S K OW2\n"
  "unethical AH0 N EH1 TH IH0 K AH0 L\n"
  "uneven AH0 N IY1 V AH0 N\n"
  "unexpected AH2 N IH0 K S P EH1 K T IH0 D\n"
  "unexpectedly AH2 N IH0 K S P EH1 K T IH0 D L IY0\n"
  "unexplained AH2 N IH0 K S P L EY1 N D\n"
  "unfamiliar AH2 N F AH0 M IH1 L Y ER0\n"
  "unforgettable AH2 N F ER0 G EH1 T AH0 B AH0 L\n"
  "unfortunate AH0 N F AO1 R CH AH0 N AH0 T\n"
  "unfortunately AH0 N F AO1 R CH AH0 N AH0 T L IY0\n"
  "ungrateful AH0 N G R EY1 T F AH0 L\n"
  "unhealthy AH0 N HH EH1 L TH IY0\n"
  "unheard AH0 N HH ER1 D\n"
  "uni Y UW1 N IY0\n"
  "unidentified AH2 N AY0 D EH1 N T AH0 F AY2 D\n"
  "unification Y UW2 N AH0 F AH0 K EY1 SH AH0 N\n"
  "unified Y UW1 N AH0 F AY2 D\n"
  "uniform Y UW1 N AH0 F AO2 R M\n"
  "uniforms Y UW1 N AH0 F AO2 R M Z\n"
  "unilateral Y UW2 N AH0 L AE1 T ER0 AH0 L\n"
  "unintended AH2 N IH0 N T EH1 N D IH0 D\n"
  "uninterrupted AH2 N IH0 N T ER0 AH1 P T IH0 D\n"
  "union Y UW1 N Y AH0 N\n"
  "unionist Y UW1 N Y AH0 N AH0 S T\n"
  "unions Y UW1 N Y AH0 N Z\n"
  "unison Y UW1 N AH0 S AH0 N\n"
  "universal Y UW2 N AH0 V ER1 S AH0 L\n"
  "universally Y UW2 N AH0 V ER1 S AH0 L IY0\n"
  "universe Y UW1 N AH0 V ER2 S\n"
  "universities Y UW2 N AH0 V ER1 S AH0 T IY0 Z\n"
  "university Y UW2 N AH0 V ER1 S AH0 T IY0\n"
  "unknown AH0 N N OW1 N\n"
  "unlawful AH0 N L AO1 F AH0 L\n"
  "unlike AH0 N L AY1 K\n"
  "unlikely AH0 N L AY1 K L IY0\n"
  "unmarried AH0 N M EH1 R IY0 D\n"
  "unnamed AH0 N N EY1 M D\n"
  "unnatural AH0 N N AE1 CH ER0 AH0 L\n"
  "unnecessarily AH0 N N EH1 S AH0 S EH2 R AH0 L IY0\n"
  "unnecessary AH0 N N EH1 S AH0 S EH2 R IY0\n"
  "unnoticed AH0 N N OW1 T IH0 S T\n"
  "uno AH0 N OW1\n"
  "unofficial AH2 N AH0 F IH1 SH AH0 L\n"
  "unpleasant AH0 N P L EH1 Z AH0 N T\n"
  "unpopular AH2 N P AA1 P Y AH0 L ER0\n"
  "unprecedented AH0 N P R EH1 S IH0 D EH2 N T IH0 D\n"
  "unpredictable AH2 N P R IH0 D IH1 K T AH0 B AH0 L\n"
  "unprepared AH2 N P R IY0 P EH1 R D\n"
  "unprofessional AH2 N P R AH0 F EH1 SH AH0 N AH0 L\n"
  "unprotected AH2 N P R AH0 T EH1 K T IH0 D\n"
  "unreasonable AH0 N R IY1 Z N AH0 B AH0 L\n"
  "unrelated AH2 N R IH0 L EY1 T IH0 D\n"
  "unreliable AH2 N R IH0 L AY1 AH0 B AH0 L\n"
  "unresolved AH0 N R IH0 Z AA1 L V D\n"
  "unrestricted AH2 N R IY0 S T R IH1 K T IH0 D\n"
  "unspecified AH0 N S P EH1 S AH0 F AY2 D\n"
  "unstable AH0 N S T EY1 B AH0 L\n"
  "unsuccessful AH2 N S AH0 K S EH1 S F AH0 L\n"
  "unsuccessfully AH2 N S AH0 K S EH1 S F AH0 L IY0\n"
  "unsuitable AH0 N S UW1 T AH0 B AH0 L\n"
  "unsure AH0 N SH UH1 R\n"
  "untouched AH0 N T AH1 CH T\n"
  "unveiled AH0 N V EY1 L D\n"
  "unwanted AH0 N W AO1 N T IH0 D\n"
  "upbringing AH1 P B R IH2 NG IH0 NG\n"
  "upcoming AH1 P K AH2 M IH0 NG\n"
  "upfront AH1 P F R AH2 N T\n"
  "upheld AH0 P HH EH1 L D\n"
  "uphill AH1 P HH IH1 L\n"
  "uphold AH0 P HH OW1 L D\n"
  "upon AH0 P AA1 N\n"
  "upsetting AH0 P S EH1 T IH0 NG\n"
  "upstairs AH0 P S T EH1 R Z\n"
  "uptown AH1 P T AW1 N\n"
  "upward AH1 P W ER0 D\n"
  "upwards AH1 P W ER0 D Z\n"
  "uranium Y ER0 EY1 N IY0 AH0 M\n"
  "urban ER1 B AH0 N\n"
  "urdu ER0 D UW1\n"
  "urgency ER1 JH AH0 N S IY0\n"
  "urgent ER1 JH AH0 N T\n"
  "urgently ER1 JH AH0 N T L IY0\n"
  "uri Y ER1 IY0\n"
  "urinary Y ER1 AH0 N EH2 R IY0\n"
  "urine Y ER1 AH0 N\n"
  "url Y UW2 AA2 R EH1 L\n"
  "uruguay Y ER1 AH0 G W EY2\n"
  "usa Y UW2 EH2 S EY1\n"
  "usage Y UW1 S AH0 JH\n"
  "usb Y UW1 EH1 S B IY1\n"
  "usda Y UW2 EH2 S D IY2 EY1\n"
  "useful Y UW1 S F AH0 L\n"
  "usefulness Y UW1 S F AH0 L N AH0 S\n"
  "useless Y UW1 S L AH0 S\n"
  "uss Y UW2 EH2 S EH1 S\n"
  "ussr Y UW2 EH2 S EH2 S AA1 R\n"
  "usually Y UW1 ZH AH0 W AH0 L IY0\n"
  "utah Y UW1 T AO2\n"
  "utilities Y UW0 T IH1 L AH0 T IY0 Z\n"
  "utility Y UW0 T IH1 L AH0 T IY0\n"
  "utilization Y UW2 T AH0 L AH0 Z EY1 SH AH0 N\n"
  "utilize Y UW1 T AH0 L AY2 Z\n"
  "utilized Y UW1 T AH0 L AY2 Z D\n"
  "utilizes Y UW1 T AH0 L AY2 Z IH0 Z\n"
  "utilizing Y UW1 T AH0 L AY2 Z IH0 NG\n"
  "utopia Y UW0 T OW1 P IY0 AH0\n"
  "uv Y UW1 V IY1\n"
  "v V IY1\n"
  "vacancies V EY1 K AH0 N S IY0 Z\n"
  "vacancy V EY1 K AH0 N S IY0\n"
  "vacant V EY1 K AH0 N T\n"
  "vacated V EY0 K EY1 T IH0 D\n"
  "vacation V EY0 K EY1 SH AH0 N\n"
  "vacations V EY0 K EY1 SH AH0 N Z\n"
  "vaccinated V AE1 K S AH0 N EY0 T IH0 D\n"
  "vaccination V AE0 K S AH0 N EY1 SH AH0 N\n"
  "vaccine V AE2 K S IY1 N\n"
  "vaccines V AE2 K S IY1 N Z\n"
  "vacuum V AE1 K Y UW0 M\n"
  "vagina V AH0 JH AY1 N AH0\n"
  "vaginal V AH0 JH AY1 N AH0 L\n"
  "vague V EY1 G\n"
  "vaguely V EY1 G L IY0\n"
  "valencia V AH0 L EH1 N S IY0 AH0\n"
  "valentine V AE1 L AH0 N T AY2 N\n"
  "valerie V AE1 L ER0 IY0\n"
  "valiant V AE1 L Y AH0 N T\n"
  "validate V AE1 L AH0 D EY0 T\n"
  "validated V AE1 L AH0 D EY0 T IH0 D\n"
  "validation V AE2 L AH0 D EY1 SH AH0 N\n"
  "validity V AH0 L IH1 D AH0 T IY0\n"
  "valley V AE1 L IY0\n"
  "valleys V AE1 L IY0 Z\n"
  "valuable V AE1 L Y AH0 B AH0 L\n"
  "valuation V AE0 L Y UW0 EY1 SH AH0 N\n"
  "value V AE1 L Y UW0\n"
  "valued V AE1 L Y UW0 D\n"
  "values V AE1 L Y UW0 Z\n"
  "valve V AE1 L V\n"
  "valves V AE1 L V Z\n"
  "vancouver V AE0 N K UW1 V ER0\n"
  "vandalism V AE1 N D AH0 L IH0 Z AH0 M\n"
  "vanessa V AH0 N EH1 S AH0\n"
  "vanguard V AE1 N G AA2 R D\n"
  "vanilla V AH0 N IH1 L AH0\n"
  "vapor V EY1 P ER0\n"
  "vargas V AA1 R G AH0 S\n"
  "variability V EH0 R IY0 AH0 B IH1 L IH0 T IY0\n"
  "variable V EH1 R IY0 AH0 B AH0 L\n"
  "variables V EH1 R IY0 AH0 B AH0 L Z\n"
  "variance V EH1 R IY0 AH0 N S\n"
  "variant V EH1 R IY0 AH0 N T\n"
  "variants V EH1 R IY0 AH0 N T S\n"
  "variation V EH2 R IY0 EY1 SH AH0 N\n"
  "variations V EH2 R IY0 EY1 SH AH0 N Z\n"
  "varies V EH1 R IY0 Z\n"
  "varieties V ER0 AY1 AH0 T IY0 Z\n"
  "variety V ER0 AY1 AH0 T IY0\n"
  "various V EH1 R IY0 AH0 S\n"
  "vary V EH1 R IY0\n"
  "varying V EH1 R IY0 IH0 NG\n"
  "vascular V AE1 S K Y AH0 L ER0\n"
  "vatican V AE1 T IH0 K AH0 N\n"
  "vaughan V AO1 N\n"
  "vee V IY1\n"
  "vega V EY1 G AH0\n"
  "vegan V EH1 G AH0 N\n"
  "vegas V EY1 G AH0 S\n"
  "vegetable V EH1 JH T AH0 B AH0 L\n"
  "vegetables V EH1 JH T AH0 B AH0 L Z\n"
  "vegetarian V EH2 JH AH0 T EH1 R IY2 AH0 N\n"
  "vegetation V EH2 JH AH0 T EY1 SH AH0 N\n"
  "veggie V EH1 JH IY0\n"
  "veggies V EH1 JH IY0 Z\n"
  "vehicle V IY1 HH IH0 K AH0 L\n"
  "vehicles V IY1 HH IH0 K AH0 L Z\n"
  "veil V EY1 L\n"
  "veiled V EY1 L D\n"
  "vein V EY1 N\n"
  "veins V EY1 N Z\n"
  "velocity V AH0 L AA1 S AH0 T IY0\n"
  "velvet V EH1 L V AH0 T\n"
  "venetian V AH0 N IY1 SH AH0 N\n"
  "venezuela V EH2 N IH0 Z W EY1 L AH0\n"
  "venezuelan V EH2 N IH0 Z W EY1 L AH0 N\n"
  "vengeance V EH1 N JH AH0 N S\n"
  "ventilation V EH2 N T AH0 L EY1 SH AH0 N\n"
  "ventura V EH0 N CH ER1 AH0\n"
  "venues V EH1 N UW0 Z\n"
  "venus V IY1 N AH0 S\n"
  "vera V EH1 R AH0\n"
  "verbally V ER0 B AE1 L IY0\n"
  "verde V ER1 D IY0\n"
  "verification V EH2 R AH0 F AH0 K EY1 SH AH0 N\n"
  "verified V EH1 R AH0 F AY2 D\n"
  "verify V EH1 R AH0 F AY2\n"
  "verizon V EH2 R AY1 Z AH0 N\n"
  "vermont V ER0 M AA1 N T\n"
  "veronica V ER0 AA1 N IH0 K AH0\n"
  "versa V ER1 S AH0\n"
  "versailles V EH0 R S AY1\n"
  "versatile V ER1 S AH0 T AH0 L\n"
  "versatility V ER2 S AH0 T IH1 L AH0 T IY0\n"
  "version V ER1 ZH AH0 N\n"
  "versions V ER1 ZH AH0 N Z\n"
  "vertically V ER1 T IH0 K L IY0\n"
  "very V EH1 R IY0\n"
  "vessel V EH1 S AH0 L\n"
  "vessels V EH1 S AH0 L Z\n"
  "veteran V EH1 T ER0 AH0 N\n"
  "veterans V EH1 T ER0 AH0 N Z\n"
  "veterinary V EH1 T R AH0 N EH2 R IY0\n"
  "veto V IY1 T OW2\n"
  "vi V AY1\n"
  "via V AY1 AH0\n"
  "viability V AY0 AH0 B IH1 L AH0 T IY0\n"
  "viable V AY1 AH0 B AH0 L\n"
  "vibrant V AY1 B R AH0 N T\n"
  "vibrating V AY1 B R EY0 T IH0 NG\n"
  "vibration V AY0 B R EY1 SH AH0 N\n"
  "vibrations V AY0 B R EY1 SH AH0 N Z\n"
  "victor V IH1 K T ER0\n"
  "victoria V IH0 K T AO1 R IY0 AH0\n"
  "victorian V IH0 K T AO1 R IY0 AH0 N\n"
  "victories V IH1 K T ER0 IY0 Z\n"
  "victorious V IH0 K T AO1 R IY0 AH0 S\n"
  "victory V IH1 K T ER0 IY0\n"
  "videos V IH1 D IY0 OW0 Z\n"
  "vienna V IY0 EH1 N AH0\n"
  "vietnam V IY0 EH2 T N AA1 M\n"
  "vietnamese V IY0 EH2 T N AA0 M IY1 S\n"
  "vigilant V IH1 JH AH0 L AH0 N T\n"
  "vigilante V IH2 JH AH0 L AE1 N T IY0\n"
  "vigorous V IH1 G ER0 AH0 S\n"
  "vigorously V IH1 G ER0 AH0 S L IY0\n"
  "villa V IH1 L AH0\n"
  "villain V IH1 L AH0 N\n"
  "villains V IH1 L AH0 N Z\n"
  "villas V IH1 L AH0 Z\n"
  "vincent V IH1 N S AH0 N T\n"
  "vinci V IH1 N S IY0\n"
  "vinegar V IH1 N AH0 G ER0\n"
  "vineyard V IH1 N Y ER0 D\n"
  "vineyards V IH1 N Y ER0 D Z\n"
  "vinyl V AY1 N AH0 L\n"
  "viola V AY0 OW1 L AH0\n"
  "violate V AY1 AH0 L EY0 T\n"
  "violated V AY1 AH0 L EY0 T IH0 D\n"
  "violates V AY1 AH0 L EY0 T S\n"
  "violating V AY1 AH0 L EY0 T IH0 NG\n"
  "violation V AY0 AH0 L EY1 SH AH0 N\n"
  "violations V AY0 AH0 L EY1 SH AH0 N Z\n"
  "violence V AY1 AH0 L AH0 N S\n"
  "violent V AY1 AH0 L AH0 N T\n"
  "violently V AY1 AH0 L AH0 N T L IY0\n"
  "violet V AY1 AH0 L IH0 T\n"
  "violin V AY0 AH0 L IH1 N\n"
  "vip V IY2 AY2 P IY1\n"
  "virgil V ER1 JH AH0 L\n"
  "virginia V ER0 JH IH1 N Y AH0\n"
  "virgins V ER1 JH AH0 N Z\n"
  "virtue V ER1 CH UW0\n"
  "virtues V ER1 CH UW0 Z\n"
  "viruses V AY1 R AH0 S AH0 Z\n"
  "vis V IH1 S\n"
  "visa V IY1 Z AH0\n"
  "visas V IY1 Z AH0 Z\n"
  "visibility V IH2 Z AH0 B IH1 L IH0 T IY0\n"
  "visible V IH1 Z AH0 B AH0 L\n"
  "visibly V IH1 Z AH0 B L IY0\n"
  "visionary V IH1 ZH AH0 N EH2 R IY0\n"
  "visit V IH1 Z IH0 T\n"
  "visits V IH1 Z IH0 T S\n"
  "vista V IH1 S T AH0\n"
  "visual V IH1 ZH AH0 W AH0 L\n"
  "visualization V IH2 ZH W AH0 L AH0 Z EY1 SH AH0 N\n"
  "visualize V IH1 ZH W AH0 L AY2 Z\n"
  "visually V IH1 ZH W AH0 L IY0\n"
  "visuals V IH1 ZH W AH0 L Z\n"
  "vita V AY1 T AH0\n"
  "vital V AY1 T AH0 L\n"
  "vitality V AY0 T AE1 L AH0 T IY0\n"
  "vitamin V AY1 T AH0 M AH0 N\n"
  "vitamins V AY1 T AH0 M AH0 N Z\n"
  "viva V IY1 V AH0\n"
  "vivian V IH1 V IY0 AH0 N\n"
  "vivid V IH1 V AH0 D\n"
  "vividly V IH1 V AH0 D L IY0\n"
  "vivo V IY1 V OW0\n"
  "vladimir V L AE1 D AH0 M IH0 R\n"
  "vocabulary V OW0 K AE1 B Y AH0 L EH2 R IY0\n"
  "vocal V OW1 K AH0 L\n"
  "vocalist V OW1 K AH0 L IH0 S T\n"
  "vocals V OW1 K AH0 L Z\n"
  "vocational V OW0 K EY1 SH AH0 N AH0 L\n"
  "vodka V AA1 D K AH0\n"
  "vogue V OW1 G\n"
  "voicemail V OY1 S M EY2 L\n"
  "volatile V AA1 L AH0 T AH0 L\n"
  "volatility V AA2 L AH0 T IH1 L AH0 T IY0\n"
  "volcano V AA0 L K EY1 N OW0\n"
  "volcanoes V AA0 L K EY1 N OW0 Z\n"
  "volkswagen V OW1 L K S W AE2 G AH0 N\n"
  "volt V OW1 L T\n"
  "voltage V OW1 L T AH0 JH\n"
  "volume V AA1 L Y UW0 M\n"
  "volumes V AA1 L Y UW0 M Z\n"
  "voluntarily V AA2 L AH0 N T EH1 R AH0 L IY0\n"
  "voluntary V AA1 L AH0 N T EH0 R IY0\n"
  "volunteer V AA2 L AH0 N T IH1 R\n"
  "volunteered V AA2 L AH0 N T IH1 R D\n"
  "volunteering V AO2 L AH0 N T IH1 R IH0 NG\n"
  "volunteers V AA2 L AH0 N T IH1 R Z\n"
  "volvo V OW1 L V OW0\n"
  "vomit V AA1 M AH0 T\n"
  "vomiting V AA1 M AH0 T IH0 NG\n"
  "von V AO1 N\n"
  "voodoo V UW1 D UW2\n"
  "voters V OW1 T ER0 Z\n"
  "vow V AW1\n"
  "vowed V AW1 D\n"
  "vowel V AW1 AH0 L\n"
  "vows V AW1 Z\n"
  "vp V IY2 P IY1\n"
  "vs V IY1 EH1 S\n"
  "vu V UW1\n"
  "vulcan V AH1 L K AH0 N\n"
  "vulnerability V AH2 L N ER0 AH0 B IH1 L IH0 T IY0\n"
  "w D AH1 B AH0 L Y UW0\n"
  "wa W AA1\n"
  "waffle W AA1 F AH0 L\n"
  "wah W AA1\n"
  "waitress W EY1 T R AH0 S\n"
  "wakefield W EY1 K F IY2 L D\n"
  "wal W AO1 L\n"
  "wallace W AO1 L AH0 S\n"
  "wallet W AO1 L AH0 T\n"
  "wallets W AO1 L AH0 T S\n"
  "walnut W AO1 L N AH2 T\n"
  "waltz W AO1 L T S\n"
  "wan W AA1 N\n"
  "wand W AA1 N D\n"
  "wanda W AA1 N D AH0\n"
  "wander W AA1 N D ER0\n"
  "wandered W AA1 N D ER0 D\n"
  "wanderers W AA1 N D ER0 ER0 Z\n"
  "wandering W AA1 N D ER0 IH0 NG\n"
  "wanna W AA1 N AH0\n"
  "wannabe W AA1 N AH0 B IY2\n"
  "want W AA1 N T\n"
  "wanted W AO1 N T IH0 D\n"
  "wanting W AA1 N T IH0 NG\n"
  "wants W AA1 N T S\n"
  "warden W AO1 R D AH0 N\n"
  "ware W EH1 R\n"
  "warehouse W EH1 R HH AW2 S\n"
  "warehouses W EH1 R HH AW2 Z IH0 Z\n"
  "warning W AO1 R N IH0 NG\n"
  "warrant W AO1 R AH0 N T\n"
  "warranted W AO1 R AH0 N T IH0 D\n"
  "warrants W AO1 R AH0 N T S\n"
  "warranty W AO1 R AH0 N T IY0\n"
  "warren W AO1 R AH0 N\n"
  "warrior W AO1 R IY0 ER0\n"
  "warriors W AO1 R IY0 ER0 Z\n"
  "wartime W AO1 R T AY2 M\n"
  "wary W EH1 R IY0\n"
  "waste W EY1 S T\n"
  "wasted W EY1 S T IH0 D\n"
  "wasteful W EY1 S T F AH0 L\n"
  "wastes W EY1 S T S\n"
  "wastewater W EY1 S T W AO2 T ER0\n"
  "wasting W EY1 S T IH0 NG\n"
  "wat W AO1 T\n"
  "water W AO1 T ER0\n"
  "watered W AO1 T ER0 D\n"
  "waterfall W AO1 T ER0 F AO2 L\n"
  "waterfalls W AO1 T ER0 F AO2 L Z\n"
  "waterfront W AO1 T ER0 F R AH2 N T\n"
  "watering W AO1 T ER0 IH0 NG\n"
  "waterloo W AO1 T ER0 L UW2\n"
  "watermelon W AO1 T ER0 M EH2 L AH0 N\n"
  "waterproof W AO1 T ER0 P R UW2 F\n"
  "waters W AO1 T ER0 Z\n"
  "watershed W AO1 T ER0 SH EH2 D\n"
  "waterways W AO1 T ER0 W EY2 Z\n"
  "watford W AO1 T F ER0 D\n"
  "watts W AA1 T S\n"
  "wavelength W EY1 V L EH2 NG TH\n"
  "ways W EY1 Z\n"
  "weaken W IY1 K AH0 N\n"
  "weakened W IY1 K AH0 N D\n"
  "weakening W IY1 K AH0 N IH0 NG\n"
  "weakest W IY1 K AH0 S T\n"
  "weakness W IY1 K N AH0 S\n"
  "weaknesses W IY1 K N AH0 S AH0 Z\n"
  "wealth W EH1 L TH\n"
  "wealthiest W EH1 L TH IY0 AH0 S T\n"
  "wealthy W EH1 L TH IY0\n"
  "weapon W EH1 P AH0 N\n"
  "weaponry W EH1 P AH0 N R IY0\n"
  "weapons W EH1 P AH0 N Z\n"
  "wear W EH1 R\n"
  "wearable W EH1 R AH0 B AH0 L\n"
  "wearing W EH1 R IH0 NG\n"
  "wears W EH1 R Z\n"
  "weary W IH1 R IY0\n"
  "weather W EH1 DH ER0\n"
  "weber W EH1 B ER0\n"
  "wednesday W EH1 N Z D IY0\n"
  "wei W EY1\n"
  "weighed W EY1 D\n"
  "weighs W EY1 Z\n"
  "weird W IH1 R D\n"
  "weirdest W IH1 R D AH0 S T\n"
  "weirdo W IH1 R D OW0\n"
  "weiss W AY1 S\n"
  "wellness W EH1 L N AH0 S\n"
  "wenger W EH1 NG ER0\n"
  "werewolf W EH1 R W UH2 L F\n"
  "wes W EH1 S\n"
  "westward W EH1 S T W ER0 D\n"
  "wharf W AO1 R F\n"
  "what W AH1 T\n"
  "whatever W AH2 T EH1 V ER0\n"
  "whats W AH0 T S\n"
  "whatsapp W AH2 T S AA1 P\n"
  "whatsoever W AH2 T S OW0 EH1 V ER0\n"
  "whereabouts W EH1 R AH0 B AW2 T S\n"
  "whereas W EH0 R AE1 Z\n"
  "whereby W EH0 R B AY1\n"
  "wherever W EH0 R EH1 V ER0\n"
  "whilst W AY1 L S T\n"
  "whiskey W IH1 S K IY0\n"
  "whispered W IH1 S P ER0 D\n"
  "whispering W IH1 S P ER0 IH0 NG\n"
  "whistle W IH1 S AH0 L\n"
  "whistles W IH1 S AH0 L Z\n"
  "whitehall W AY1 T HH AO2 L\n"
  "whitman W IH1 T M AH0 N\n"
  "whoa W OW1\n"
  "wholesale HH OW1 L S EY2 L\n"
  "wholesome HH OW1 L S AH0 M\n"
  "whoops W UW1 P S\n"
  "whore HH AO1 R\n"
  "whores HH AO1 R Z\n"
  "why W AY1\n"
  "wichita W IH1 CH AH0 T AO2\n"
  "wicked W IH1 K AH0 D\n"
  "wicket W IH1 K AH0 T\n"
  "wickets W IH1 K AH0 T S\n"
  "widened W AY1 D AH0 N D\n"
  "widening W AY1 D AH0 N IH0 NG\n"
  "widespread W AY1 D S P R EH1 D\n"
  "wifi W AY1 F AY2\n"
  "wii W IY1\n"
  "wiki W IH1 K IY2\n"
  "wikipedia W IH1 K IY0 P IY2 D IY2 AH0\n"
  "wilderness W IH1 L D ER0 N AH0 S\n"
  "wildfire W AY1 L D F AY2 ER0\n"
  "wildlife W AY1 L D L AY2 F\n"
  "willard W IH1 L ER0 D\n"
  "william W IH1 L Y AH0 M\n"
  "williams W IH1 L Y AH0 M Z\n"
  "williamson W IH1 L Y AH0 M S AH0 N\n"
  "willingness W IH1 L IH0 NG N AH0 S\n"
  "wiltshire W IH1 L CH AY2 R\n"
  "wimbledon W IH1 M B AH0 L D AH0 N\n"
  "window W IH1 N D OW0\n"
  "windows W IH1 N D OW0 Z\n"
  "windshield W IH1 N D SH IY2 L D\n"
  "windsor W IH1 N Z ER0\n"
  "winged W IH1 NG D\n"
  "winger W IH1 NG ER0\n"
  "wingers W IH1 NG ER0 Z\n"
  "winnipeg W IH1 N IH0 P AH0 G\n"
  "wireless W AY1 R L IH0 S\n"
  "wisconsin W IH0 S K AA1 N S AH0 N\n"
  "wisdom W IH1 Z D AH0 M\n"
  "withdrawal W IH0 DH D R AO1 AH0 L\n"
  "withdrawals W IH0 TH D R AO1 AH0 L Z\n"
  "withdrew W IH0 TH D R UW1\n"
  "witness W IH1 T N AH0 S\n"
  "witnessed W IH1 T N AH0 S T\n"
  "witnesses W IH1 T N AH0 S AH0 Z\n"
  "witnessing W IH1 T N AH0 S IH0 NG\n"
  "wizard W IH1 Z ER0 D\n"
  "wizards W IH1 Z ER0 D Z\n"
  "wm W IH1 L Y AH0 M\n"
  "woken W OW1 K AH0 N\n"
  "wolf W UH1 L F\n"
  "wolfe W UH1 L F\n"
  "wolfgang W UH1 L F G AE2 NG\n"
  "wolverine W UH2 L V ER0 IY1 N\n"
  "wolves W UH1 L V Z\n"
  "woman W UH1 M AH0 N\n"
  "womb W UW1 M\n"
  "women W IH1 M AH0 N\n"
  "wondered W AH1 N D ER0 D\n"
  "wonderful W AH1 N D ER0 F AH0 L\n"
  "wonderfully W AH1 N D ER0 F AH0 L IY0\n"
  "wondering W AH1 N D ER0 IH0 NG\n"
  "wont W OW1 N T\n"
  "wooded W UH1 D IH0 D\n"
  "wooden W UH1 D AH0 N\n"
  "wool W UH1 L\n"
  "worcester W UH1 S T ER0\n"
  "wordpress W ER1 D P R IH0 S\n"
  "worn W AO1 R N\n"
  "worries W ER1 IY0 Z\n"
  "worshipped W ER1 SH AH0 P T\n"
  "worthless W ER1 TH L AH0 S\n"
  "worthwhile W ER1 TH W AY1 L\n"
  "worthy W ER1 DH IY0\n"
  "wounded W UW1 N D IH0 D\n"
  "wounds W UW1 N D Z\n"
  "woven W OW1 V AH0 N\n"
  "wow W AW1\n"
  "wrestle R EH1 S AH0 L\n"
  "wrestler R EH1 S AH0 L ER0\n"
  "wrestlers R EH1 S L ER0 Z\n"
  "wrestling R EH1 S L IH0 NG\n"
  "wretched R EH1 CH IH0 D\n"
  "written R IH1 T AH0 N\n"
  "wrongdoing R AO1 NG D UW0 IH0 NG\n"
  "wrongful R AO1 NG F AH0 L\n"
  "ws D AH1 B AH0 L Y UW0 EH1 S\n"
  "wu W UW1\n"
  "wyatt W AY1 AH0 T\n"
  "x EH1 K S\n"
  "xavier Z EY1 V Y ER0\n"
  "xbox EH1 K S B AA2 K S\n"
  "xi SH IY1\n"
  "xiao ZH AW1\n"
  "xml EH2 K S EH2 M EH1 L\n"
  "xray EH1 K S R EY2\n"
  "xu Z UW1\n"
  "y W AY1\n"
  "ya Y AA1\n"
  "yacht Y AA1 T\n"
  "yah Y AA1\n"
  "yahoo Y AA1 HH UW2\n"
  "yamaha Y AA1 M AA0 HH AA2\n"
  "yankee Y AE1 NG K IY0\n"
  "yankees Y AE1 NG K IY0 Z\n"
  "yea Y EY1\n"
  "yeah Y AE1\n"
  "year Y IH1 R\n"
  "yearbook Y IH1 R B UH2 K\n"
  "yearly Y IH1 R L IY0\n"
  "years Y IH1 R Z\n"
  "yemen Y EH1 M AH0 N\n"
  "yi Y IY1\n"
  "yoga Y OW1 G AH0\n"
  "yogurt Y OW1 G ER0 T\n"
  "yorkshire Y AO1 R K SH ER0\n"
  "yosemite Y OW0 S EH1 M IH0 T IY0\n"
  "you Y UW1\n"
  "younger Y AH1 NG G ER0\n"
  "youngest Y AH1 NG G AH0 S T\n"
  "your Y AO1 R\n"
  "yours Y UH1 R Z\n"
  "yourself Y ER0 S EH1 L F\n"
  "yourselves Y UH0 R S EH1 L V Z\n"
  "youthful Y UW1 TH F AH0 L\n"
  "youtube Y UW1 T Y UW2 B\n"
  "yu Y UW1\n"
  "yuan Y UW0 AA1 N\n"
  "yugoslavia Y UW2 G OW0 S L AA1 V IY0 AH0\n"
  "yuri Y UH1 R IY0\n"
  "yvonne IH2 V AA1 N\n"
  "z Z IY1\n"
  "zach Z AE1 K\n"
  "zambia Z AE1 M B IY0 AH0\n"
  "zara Z AE1 R AH0\n"
  "zealand Z IY1 L AH0 N D\n"
  "zebra Z IY1 B R AH0\n"
  "zee Z IY1\n"
  "zelda Z EH1 L D AH0\n"
  "zeppelin Z EH1 P IH0 L IH0 N\n"
  "zero Z IH1 R OW0\n"
  "zeus Z UW1 S\n"
  "zhang ZH AE1 NG\n"
  "zhou ZH UW1\n"
  "zimbabwe Z IH0 M B AA1 B W EY0\n"
  "zimmerman Z IH1 M ER0 M AH0 N\n"
  "zinc Z IH1 NG K\n"
  "zion Z AY1 AH0 N\n"
  "zionist Z AY1 AH0 N IH0 S T\n"
  "zodiac Z OW1 D IY0 AE2 K\n"
  "zoe Z OW1 IY0\n"
  "zombies Z AA1 M B IY0 Z\n"
  "zuckerberg Z AH1 K ER0 B ER2 G\n"
  "zulu Z UW1 L UW2\n"
  "zurich Z UH1 R IH0 K\n";

const unsigned sotto_tts_robot_len = 4128;
const unsigned char sotto_tts_robot[] = {
  83, 84, 84, 49, 2, 34, 188, 0, 50, 50, 25, 15, 25, 10, 20, 10, 20, 15, 30, 10, 30, 10, 20, 10,
  30, 20, 27, 10, 15, 10, 25, 15, 25, 15, 30, 10, 20, 10, 25, 10, 10, 10, 25, 25, 10, 10, 15, 15,
  10, 10, 8, 8, 12, 12, 15, 15, 10, 10, 15, 15, 15, 15, 10, 10, 10, 10, 10, 10, 15, 15, 15, 15,
  10, 10, 15, 15, 15, 15, 15, 15, 15, 15, 10, 10, 10, 10, 10, 10, 15, 15, 15, 15, 0, 0, 224, 191,
  127, 23, 156, 175, 104, 246, 110, 49, 213, 216, 237, 93, 105, 218, 28, 248, 179, 130, 86, 205, 167, 118, 75, 237,
  66, 139, 202, 42, 245, 168, 120, 222, 13, 17, 67, 158, 168, 43, 45, 222, 241, 95, 183, 254, 227, 9, 163, 46,
  33, 77, 128, 231, 93, 135, 7, 162, 145, 186, 199, 119, 69, 227, 117, 37, 163, 37, 85, 233, 214, 151, 158, 17,
  31, 94, 189, 58, 82, 166, 219, 224, 146, 133, 104, 84, 208, 42, 101, 203, 174, 210, 170, 203, 7, 93, 80, 147,
  114, 224, 249, 239, 159, 149, 156, 52, 90, 167, 11, 78, 87, 100, 124, 87, 233, 42, 229, 129, 174, 228, 94, 170,
  199, 225, 4, 92, 192, 187, 170, 166, 242, 244, 200, 87, 253, 235, 102, 63, 239, 38, 160, 9, 76, 212, 117, 168,
  132, 29, 161, 235, 80, 9, 160, 80, 213, 191, 195, 86, 206, 236, 8, 27, 7, 42, 97, 189, 2, 37, 137, 194,
  160, 180, 148, 169, 119, 205, 195, 200, 25, 232, 206, 94, 55, 224, 153, 205, 75, 11, 2, 21, 234, 112, 66, 152,
  65, 150, 73, 83, 121, 62, 250, 251, 103, 43, 60, 197, 23, 239, 86, 104, 217, 113, 220, 85, 218, 76, 222, 161,
  106, 233, 140, 195, 106, 215, 212, 1, 4, 210, 46, 42, 228, 128, 150, 221, 25, 187, 122, 100, 178, 245, 131, 226,
  72, 100, 43, 132, 108, 61, 15, 103, 24, 44, 115, 212, 60, 158, 104, 181, 33, 236, 48, 159, 202, 82, 152, 135,
  199, 55, 131, 238, 160, 128, 111, 245, 214, 44, 86, 39, 236, 178, 130, 134, 66, 156, 33, 217, 30, 64, 40, 171,
  138, 219, 57, 4, 192, 127, 255, 108, 49, 92, 78, 129, 93, 75, 101, 2, 12, 187, 43, 206, 48, 100, 117, 139,
  245, 125, 9, 255, 162, 193, 53, 61, 215, 197, 86, 124, 21, 167, 171, 81, 219, 115, 123, 87, 154, 54, 58, 35,
  156, 210, 238, 173, 158, 93, 80, 7, 44, 238, 178, 74, 121, 222, 66, 37, 65, 125, 106, 219, 235, 130, 171, 161,
  114, 208, 5, 165, 142, 129, 47, 124, 148, 143, 202, 106, 21, 84, 75, 179, 200, 238, 129, 193, 179, 162, 85, 108,
  68, 108, 151, 171, 160, 40, 148, 245, 210, 223, 191, 155, 64, 27, 131, 65, 215, 205, 164, 3, 149, 46, 40, 221,
  194, 91, 89, 75, 194, 59, 15, 186, 74, 187, 51, 11, 117, 149, 30, 212, 140, 237, 74, 238, 86, 246, 209, 205,
  107, 147, 219, 179, 107, 151, 192, 27, 95, 247, 163, 107, 61, 249, 44, 56, 165, 82, 85, 225, 21, 204, 34, 227,
  187, 84, 125, 40, 39, 119, 237, 135, 1, 60, 239, 122, 101, 54, 241, 80, 5, 165, 141, 189, 30, 203, 46, 72,
  150, 155, 85, 246, 86, 158, 84, 254, 255, 119, 209, 50, 20, 106, 234, 130, 123, 99, 246, 211, 53, 5, 188, 236,
  163, 202, 165, 215, 170, 74, 24, 237, 80, 145, 143, 174, 127, 134, 50, 251, 93, 80, 1, 39, 142, 186, 146, 161,
  228, 18, 117, 235, 143, 70, 39, 234, 130, 23, 200, 46, 218, 29, 209, 119, 96, 41, 123, 124, 215, 27, 159, 209,
  66, 151, 87, 113, 168, 119, 83, 19, 150, 93, 61, 159, 208, 206, 179, 166, 98, 232, 130, 70, 185, 60, 248, 15,
  168, 126, 254, 23, 21, 194, 252, 252, 79, 130, 203, 106, 225, 146, 106, 42, 255, 253, 187, 118, 227, 54, 46, 117,
  149, 94, 224, 15, 233, 58, 12, 8, 189, 212, 117, 120, 0, 71, 254, 123, 197, 131, 20, 124, 216, 84, 89, 132,
  144, 46, 15, 59, 111, 193, 97, 243, 10, 3, 4, 186, 14, 243, 57, 221, 119, 3, 168, 238, 8, 201, 214, 130,
  136, 195, 159, 53, 197, 115, 226, 168, 187, 30, 138, 211, 93, 247, 35, 207, 9, 132, 174, 208, 160, 75, 145, 89,
  165, 218, 192, 229, 187, 118, 227, 226, 156, 67, 217, 190, 97, 216, 169, 154, 18, 72, 20, 79, 255, 255, 108, 53,
  200, 243, 13, 221, 24, 7, 230, 171, 186, 129, 198, 134, 153, 86, 205, 187, 223, 188, 239, 118, 141, 81, 0, 208,
  181, 31, 239, 53, 54, 91, 84, 4, 231, 95, 87, 120, 44, 224, 227, 168, 127, 162, 55, 50, 209, 199, 12, 10,
  196, 155, 42, 120, 58, 169, 24, 37, 113, 117, 255, 201, 154, 103, 208, 179, 223, 141, 209, 229, 218, 188, 139, 157,
  129, 50, 94, 86, 116, 202, 136, 242, 106, 30, 51, 102, 115, 208, 199, 12, 52, 99, 157, 146, 112, 118, 236, 208,
  255, 191, 107, 42, 198, 64, 67, 215, 84, 92, 11, 196, 110, 52, 109, 243, 164, 213, 245, 80, 94, 182, 186, 159,
  19, 0, 134, 116, 149, 18, 45, 56, 232, 94, 87, 132, 80, 223, 53, 37, 162, 35, 178, 107, 74, 219, 60, 111,
  247, 243, 191, 210, 228, 172, 119, 126, 8, 7, 198, 207, 5, 102, 5, 162, 2, 69, 39, 135, 117, 211, 153, 154,
  128, 205, 114, 41, 60, 80, 158, 229, 34, 98, 160, 188, 250, 121, 176, 197, 57, 244, 44, 249, 242, 222, 169, 133,
  75, 186, 78, 252, 247, 207, 58, 132, 141, 208, 216, 69, 215, 138, 144, 191, 235, 80, 4, 251, 78, 85, 98, 37,
  77, 128, 239, 122, 131, 5, 240, 217, 207, 151, 111, 183, 186, 122, 132, 79, 12, 118, 199, 24, 84, 18, 232, 114,
  233, 53, 31, 88, 229, 195, 140, 27, 145, 232, 246, 154, 196, 64, 150, 137, 136, 82, 227, 238, 122, 122, 202, 208,
  97, 244, 67, 75, 89, 186, 93, 249, 0, 3, 84, 217, 9, 204, 128, 207, 162, 11, 40, 21, 130, 236, 162, 72,
  229, 190, 106, 129, 226, 236, 50, 255, 255, 179, 235, 243, 212, 104, 117, 215, 211, 3, 47, 207, 78, 222, 10, 8,
  16, 93, 223, 82, 178, 42, 235, 19, 25, 107, 121, 246, 7, 174, 8, 248, 110, 58, 79, 183, 87, 217, 222, 239,
  129, 98, 179, 235, 233, 17, 59, 101, 215, 211, 235, 217, 137, 166, 198, 138, 32, 206, 123, 98, 67, 43, 223, 103,
  225, 141, 3, 123, 244, 7, 168, 55, 173, 108, 58, 158, 12, 6, 89, 135, 160, 34, 207, 171, 143, 60, 48, 156,
  87, 215, 183, 204, 217, 33, 254, 64, 254, 202, 42, 165, 253, 166, 163, 158, 254, 255, 93, 135, 7, 162, 1, 186,
  160, 136, 62, 120, 117, 121, 92, 106, 77, 205, 90, 26, 108, 6, 208, 253, 200, 19, 161, 190, 203, 67, 120, 93,
  121, 183, 216, 102, 192, 246, 48, 40, 162, 209, 33, 221, 10, 33, 35, 82, 187, 126, 135, 97, 201, 119, 45, 241,
  52, 195, 51, 122, 245, 84, 180, 156, 181, 84, 149, 46, 187, 139, 129, 178, 170, 76, 215, 43, 179, 168, 191, 172,
  13, 133, 42, 0, 217, 176, 54, 91, 73, 173, 216, 18, 160, 157, 75, 109, 52, 5, 142, 160, 191, 127, 55, 93,
  30, 92, 216, 46, 15, 15, 202, 5, 93, 135, 34, 136, 12, 179, 124, 158, 75, 216, 117, 215, 67, 209, 61, 238,
  166, 203, 115, 124, 222, 205, 181, 185, 14, 160, 139, 161, 50, 63, 107, 214, 82, 208, 91, 129, 46, 15, 15, 34,
  29, 93, 137, 186, 37, 84, 186, 235, 161, 168, 34, 116, 29, 106, 179, 172, 234, 154, 167, 57, 207, 159, 29, 228,
  195, 216, 220, 186, 30, 202, 11, 252, 245, 196, 102, 238, 166, 238, 163, 166, 14, 203, 164, 71, 173, 250, 239, 59,
  8, 210, 85, 42, 98, 224, 172, 107, 233, 79, 207, 82, 54, 221, 7, 42, 135, 238, 187, 51, 1, 29, 89, 80,
  68, 95, 186, 163, 254, 109, 84, 243, 19, 183, 154, 105, 151, 201, 58, 20, 93, 6, 16, 134, 117, 222, 169, 170,
  235, 176, 106, 107, 8, 147, 240, 27, 146, 108, 250, 255, 103, 171, 51, 112, 145, 239, 54, 23, 46, 115, 220, 69,
  95, 168, 8, 161, 58, 104, 87, 216, 91, 119, 242, 25, 58, 145, 110, 141, 161, 5, 234, 221, 206, 48, 149, 69,
  187, 150, 254, 64, 144, 22, 171, 159, 147, 82, 175, 62, 198, 165, 98, 153, 28, 116, 70, 153, 95, 104, 163, 172,
  251, 75, 22, 29, 109, 162, 248, 172, 236, 161, 46, 129, 89, 30, 12, 4, 89, 179, 183, 128, 148, 218, 87, 209,
  107, 165, 16, 103, 62, 188, 246, 27, 104, 189, 117, 43, 3, 158, 255, 255, 217, 65, 54, 248, 142, 178, 14, 181,
  73, 221, 85, 211, 189, 145, 74, 141, 162, 139, 42, 220, 8, 52, 229, 169, 232, 40, 107, 74, 52, 190, 64, 22,
  20, 209, 7, 195, 110, 176, 109, 17, 72, 217, 65, 194, 151, 144, 178, 236, 172, 69, 170, 87, 29, 166, 193, 237,
  173, 58, 196, 242, 154, 161, 35, 244, 70, 202, 0, 232, 189, 27, 142, 124, 246, 157, 135, 132, 143, 168, 104, 16,
  184, 172, 77, 113, 155, 37, 119, 171, 131, 22, 75, 25, 16, 153, 32, 152, 63, 86, 194, 47, 220, 26, 79, 255,
  255, 108, 215, 60, 186, 185, 217, 220, 63, 91, 109, 170, 42, 68, 148, 178, 69, 7, 65, 6, 222, 237, 118, 61,
  247, 130, 208, 133, 5, 41, 194, 32, 251, 20, 4, 66, 72, 85, 120, 199, 135, 143, 172, 121, 102, 104, 129, 213,
  84, 60, 133, 153, 178, 49, 212, 68, 148, 251, 204, 131, 212, 180, 200, 118, 77, 133, 13, 144, 197, 14, 42, 24,
  44, 171, 130, 121, 233, 50, 82, 220, 100, 169, 170, 104, 158, 229, 150, 163, 204, 234, 30, 35, 38, 156, 240, 40,
  188, 2, 240, 223, 79, 136, 174, 103, 171, 19, 77, 220, 230, 23, 127, 156, 100, 17, 209, 59, 77, 201, 34, 162,
  207, 1, 146, 207, 204, 178, 40, 197, 137, 104, 253, 115, 206, 19, 213, 137, 167, 188, 165, 188, 71, 6, 36, 174,
  239, 108, 21, 10, 93, 203, 215, 120, 78, 61, 83, 15, 115, 64, 113, 139, 37, 5, 154, 14, 249, 60, 231, 86,
  45, 13, 149, 92, 141, 22, 195, 40, 200, 196, 19, 167, 112, 62, 4, 9, 42, 154, 138, 12, 241, 108, 117, 219,
  38, 250, 251, 243, 56, 159, 41, 189, 66, 130, 49, 35, 115, 134, 4, 19, 144, 144, 151, 104, 238, 82, 171, 12,
  144, 243, 25, 137, 57, 28, 231, 24, 236, 150, 60, 206, 103, 58, 13, 129, 45, 112, 73, 29, 243, 192, 56, 51,
  4, 230, 129, 233, 198, 183, 67, 108, 113, 105, 182, 158, 24, 171, 59, 186, 0, 208, 9, 179, 46, 126, 102, 85,
  135, 19, 75, 184, 22, 224, 127, 73, 113, 83, 29, 206, 207, 17, 193, 4, 20, 97, 227, 197, 66, 78, 236, 196,
  255, 127, 39, 186, 168, 14, 245, 68, 135, 162, 208, 203, 136, 254, 137, 205, 170, 16, 253, 47, 104, 13, 97, 85,
  221, 103, 188, 163, 68, 23, 85, 153, 215, 137, 46, 170, 131, 188, 179, 145, 181, 174, 93, 142, 255, 110, 145, 246,
  85, 137, 49, 194, 236, 89, 96, 38, 53, 197, 193, 242, 208, 124, 57, 39, 53, 14, 46, 180, 95, 93, 63, 146,
  193, 33, 234, 240, 204, 32, 72, 180, 150, 181, 40, 113, 94, 195, 168, 42, 242, 52, 137, 60, 149, 69, 137, 103,
  153, 131, 27, 2, 165, 46, 6, 228, 231, 191, 63, 78, 156, 194, 249, 123, 88, 158, 166, 164, 168, 60, 201, 34,
  164, 38, 162, 14, 43, 69, 15, 112, 148, 178, 135, 182, 39, 229, 41, 251, 202, 238, 20, 167, 205, 204, 82, 25,
  22, 114, 100, 21, 107, 208, 227, 89, 21, 158, 68, 209, 39, 225, 24, 133, 221, 84, 150, 136, 233, 120, 58, 29,
  84, 185, 196, 151, 7, 232, 178, 163, 1, 81, 18, 117, 168, 77, 10, 30, 149, 199, 214, 178, 19, 201, 127, 183,
  82, 7, 210, 218, 194, 173, 6, 172, 205, 7, 114, 171, 248, 255, 207, 146, 217, 55, 250, 156, 164, 161, 27, 224,
  57, 74, 67, 165, 40, 68, 22, 155, 190, 202, 252, 24, 15, 121, 186, 202, 97, 10, 33, 55, 30, 211, 216, 96,
  157, 45, 103, 177, 89, 44, 113, 64, 146, 217, 183, 148, 5, 165, 161, 27, 224, 57, 171, 34, 205, 8, 84, 20,
  155, 4, 128, 85, 24, 100, 204, 64, 207, 105, 64, 96, 148, 203, 179, 88, 197, 128, 8, 131, 177, 129, 33, 241,
  139, 161, 213, 215, 9, 30, 197, 166, 175, 202, 40, 175, 133, 8, 225, 54, 16, 27, 6, 19, 33, 252, 247, 7,
  66, 87, 216, 121, 140, 115, 88, 202, 65, 0, 184, 116, 49, 110, 110, 212, 33, 207, 214, 55, 158, 77, 80, 194,
  207, 68, 8, 67, 163, 67, 150, 16, 250, 34, 84, 41, 33, 116, 139, 62, 71, 12, 202, 179, 188, 195, 130, 62,
  249, 225, 136, 178, 214, 14, 113, 139, 51, 157, 40, 116, 150, 105, 45, 41, 157, 0, 209, 65, 67, 35, 82, 179,
  193, 104, 247, 234, 240, 6, 149, 193, 222, 194, 57, 164, 240, 170, 130, 68, 216, 31, 188, 148, 231, 144, 252, 32,
  40, 255, 253, 129, 162, 104, 223, 4, 242, 252, 175, 91, 62, 7, 138, 34, 198, 30, 66, 148, 186, 56, 202, 1,
  164, 33, 160, 89, 136, 211, 100, 43, 88, 94, 231, 8, 17, 175, 226, 78, 103, 30, 231, 171, 104, 141, 51, 75,
  32, 226, 54, 119, 127, 171, 39, 198, 218, 218, 5, 13, 92, 219, 247, 149, 5, 185, 89, 64, 117, 8, 80, 20,
  209, 137, 45, 224, 2, 81, 224, 140, 68, 165, 2, 85, 28, 154, 226, 54, 11, 27, 16, 207, 118, 215, 28, 36,
  14, 194, 137, 110, 207, 255, 127, 226, 139, 11, 154, 31, 200, 173, 121, 0, 121, 145, 95, 112, 113, 219, 49, 207,
  50, 16, 244, 2, 86, 89, 16, 157, 77, 116, 79, 27, 7, 244, 56, 37, 88, 209, 14, 177, 86, 144, 44, 55,
  218, 218, 4, 236, 42, 196, 179, 42, 16, 170, 136, 91, 125, 205, 246, 18, 207, 254, 139, 58, 128, 197, 82, 240,
  187, 201, 60, 91, 90, 226, 248, 121, 86, 7, 159, 103, 181, 150, 189, 82, 55, 28, 194, 150, 183, 94, 188, 169,
  249, 164, 254, 136, 103, 243, 46, 136, 240, 16, 94, 210, 229, 228, 255, 63, 200, 33, 133, 215, 122, 152, 239, 178,
  85, 29, 56, 77, 218, 94, 179, 113, 154, 180, 41, 110, 193, 126, 230, 169, 83, 1, 57, 196, 2, 24, 6, 82,
  170, 77, 229, 8, 52, 8, 210, 107, 46, 3, 156, 168, 218, 92, 78, 176, 199, 175, 70, 148, 181, 118, 222, 172,
  112, 131, 164, 191, 178, 96, 126, 130, 195, 168, 197, 57, 16, 168, 200, 133, 91, 80, 227, 116, 136, 247, 83, 49,
  232, 47, 73, 242, 153, 87, 21, 150, 205, 7, 165, 101, 200, 47, 119, 231, 89, 89, 190, 25, 132, 174, 242, 255,
  63, 171, 149, 143, 67, 88, 86, 235, 153, 7, 249, 108, 216, 50, 36, 165, 85, 75, 131, 231, 203, 147, 178, 31,
  155, 25, 116, 181, 14, 157, 21, 237, 106, 93, 44, 104, 89, 213, 154, 84, 98, 35, 105, 99, 242, 82, 88, 51,
  93, 158, 172, 48, 150, 239, 142, 102, 108, 217, 21, 105, 40, 12, 97, 94, 46, 185, 71, 117, 179, 208, 39, 73,
  239, 106, 245, 176, 99, 219, 165, 234, 114, 124, 203, 9, 10, 246, 56, 162, 19, 148, 8, 85, 38, 226, 139, 51,
  175, 247, 78, 113, 204, 37, 202, 249, 255, 95, 101, 221, 20, 216, 41, 235, 167, 27, 238, 110, 214, 207, 39, 21,
  150, 236, 32, 1, 101, 162, 205, 91, 223, 152, 3, 178, 126, 128, 200, 153, 103, 245, 72, 7, 253, 205, 162, 252,
  217, 53, 119, 68, 207, 28, 212, 50, 10, 161, 105, 135, 33, 12, 155, 87, 186, 192, 40, 122, 224, 105, 115, 52,
  66, 105, 36, 162, 179, 232, 242, 225, 18, 100, 197, 245, 117, 153, 235, 166, 213, 60, 208, 80, 21, 39, 98, 30,
  62, 138, 142, 194, 107, 189, 20, 254, 165, 37, 79, 233, 32, 123, 42, 71, 252, 255, 207, 166, 35, 63, 207, 155,
  197, 52, 180, 204, 182, 138, 105, 232, 242, 78, 85, 220, 242, 135, 209, 42, 38, 242, 165, 71, 217, 116, 102, 3,
  29, 179, 226, 190, 149, 166, 85, 211, 249, 182, 16, 168, 98, 234, 54, 91, 21, 197, 212, 237, 117, 148, 150, 71,
  74, 245, 106, 21, 83, 55, 197, 239, 89, 30, 144, 36, 89, 217, 245, 234, 50, 216, 186, 233, 74, 59, 216, 102,
  243, 244, 181, 25, 141, 138, 43, 11, 60, 209, 228, 190, 89, 56, 144, 89, 29, 193, 203, 96, 20, 221, 103, 119,
  88, 58, 252, 103, 247, 242, 132, 189, 207, 98, 74, 247, 26, 94, 69, 239, 35, 129, 51, 42, 110, 241, 45, 107,
  86, 143, 244, 101, 254, 44, 166, 131, 101, 162, 217, 116, 126, 114, 120, 103, 76, 8, 48, 144, 70, 45, 8, 15,
  173, 207, 166, 83, 52, 80, 94, 77, 23, 135, 238, 32, 42, 174, 236, 67, 72, 84, 61, 8, 92, 39, 40, 147,
  63, 14, 169, 85, 76, 144, 94, 15, 248, 255, 207, 17, 167, 80, 184, 145, 163, 180, 155, 202, 18, 12, 240, 83,
  179, 42, 154, 205, 194, 46, 231, 32, 112, 48, 36, 52, 64, 131, 96, 103, 225, 144, 246, 82, 0, 20, 224, 88,
  210, 209, 99, 143, 81, 74, 94, 5, 12, 226, 12, 188, 211, 57, 165, 94, 84, 110, 59, 138, 56, 133, 67, 119,
  148, 255, 75, 48, 108, 121, 155, 119, 46, 45, 209, 220, 76, 122, 157, 231, 185, 209, 134, 77, 8, 146, 76, 44,
  250, 28, 229, 166, 219, 172, 10, 175, 197, 36, 21, 108, 210, 2, 17, 165, 149, 252, 255, 239, 10, 191, 28, 1,
  159, 21, 77, 17, 151, 53, 171, 2, 227, 68, 68, 118, 208, 129, 248, 22, 103, 141, 168, 193, 140, 93, 21, 102,
  108, 13, 195, 216, 205, 148, 150, 119, 99, 40, 225, 75, 142, 98, 31, 59, 123, 10, 188, 17, 67, 145, 137, 216,
  43, 6, 118, 118, 53, 240, 102, 6, 54, 152, 172, 84, 227, 184, 93, 21, 160, 230, 119, 186, 137, 71, 118, 148,
  119, 85, 44, 26, 194, 97, 130, 19, 1, 126, 94, 101, 23, 68, 104, 128, 89, 111, 49, 182, 185, 210, 44, 131,
  214, 59, 254, 255, 179, 20, 110, 209, 21, 34, 177, 209, 44, 113, 68, 210, 96, 102, 245, 12, 165, 129, 65, 153,
  40, 135, 213, 25, 161, 111, 152, 166, 51, 84, 158, 44, 77, 143, 97, 217, 88, 154, 222, 68, 139, 146, 52, 117,
  199, 218, 65, 41, 156, 172, 122, 7, 211, 128, 181, 244, 27, 230, 36, 119, 240, 29, 101, 113, 186, 193, 42, 150,
  6, 6, 170, 252, 176, 94, 154, 179, 65, 97, 154, 136, 217, 132, 160, 202, 148, 142, 160, 34, 149, 11, 9, 120,
  0, 155, 106, 35, 158, 133, 85, 254, 17, 229, 14, 255, 253, 137, 96, 42, 181, 14, 16, 193, 84, 106, 213, 33,
  130, 169, 212, 170, 67, 252, 114, 70, 198, 4, 232, 248, 169, 141, 8, 18, 204, 25, 18, 80, 34, 24, 219, 57,
  77, 72, 48, 7, 208, 38, 136, 96, 42, 181, 54, 19, 171, 36, 90, 50, 33, 130, 169, 228, 164, 131, 4, 179,
  165, 230, 137, 24, 75, 172, 80, 50, 50, 22, 42, 96, 44, 102, 151, 199, 209, 231, 52, 132, 172, 156, 200, 96,
  83, 109, 11, 242, 241, 192, 156, 33, 241, 231, 185, 44, 205, 226, 192, 255, 127, 150, 67, 172, 175, 213, 48, 211,
  12, 168, 226, 97, 170, 46, 204, 123, 209, 214, 52, 229, 94, 70, 105, 122, 94, 26, 6, 116, 184, 56, 215, 14,
  233, 80, 155, 153, 3, 49, 128, 216, 2, 59, 142, 205, 203, 183, 91, 8, 135, 103, 86, 205, 65, 96, 6, 72,
  126, 99, 252, 119, 95, 170, 194, 252, 164, 66, 50, 196, 219, 92, 184, 51, 30, 167, 48, 95, 233, 42, 80, 20,
  49, 179, 115, 152, 100, 17, 243, 91, 148, 116, 54, 103, 5, 128, 103, 213, 189, 29, 227, 214, 246, 125, 189, 163,
  255, 63, 71, 148, 251, 86, 87, 144, 233, 145, 193, 169, 168, 159, 65, 186, 44, 97, 54, 97, 131, 27, 98, 252,
  119, 151, 219, 0, 249, 239, 246, 186, 195, 17, 229, 62, 186, 29, 227, 251, 12, 240, 46, 196, 247, 25, 192, 59,
  144, 6, 6, 12, 172, 152, 27, 139, 231, 217, 25, 200, 94, 96, 52, 226, 252, 195, 157, 179, 228, 69, 220, 248,
  239, 4, 148, 0, 99, 30, 0, 228, 155, 124, 169, 60, 72, 147, 182, 176, 57, 216, 151, 60, 117, 169, 164, 18,
  176, 113, 84, 232, 255, 111, 108, 24, 21, 93, 8, 183, 86, 91, 43, 59, 77, 170, 66, 224, 9, 222, 136, 205,
  82, 6, 202, 65, 162, 184, 241, 156, 131, 130, 172, 170, 24, 243, 192, 227, 141, 68, 221, 176, 183, 85, 143, 107,
  24, 117, 54, 11, 199, 226, 130, 162, 189, 50, 207, 153, 78, 79, 12, 50, 102, 160, 12, 77, 255, 12, 113, 154,
  154, 74, 137, 57, 29, 84, 149, 138, 197, 118, 2, 249, 239, 214, 187, 1, 243, 63, 250, 181, 158, 182, 86, 4,
  123, 8, 203, 230, 153, 87, 81, 254, 59, 68, 45, 137, 160, 58, 139, 186, 82, 94, 170, 26, 93, 53, 122, 181,
  41, 43, 251, 19, 248, 29, 49, 182, 26, 134, 192, 170, 108, 98, 148, 129, 85, 217, 47, 95, 89, 170, 171, 30,
  171, 128, 245, 148, 18, 155, 8, 4, 42, 13, 250, 26, 2, 35, 154, 222, 157, 133, 86, 108, 241, 109, 100, 85,
  246, 39, 8, 131, 238, 170, 238, 179, 237, 89, 12, 147, 58, 2, 249, 239, 16, 77, 168, 113, 62, 164, 154, 144,
  207, 235, 123, 245, 12, 145, 100, 187, 236, 122, 122, 128, 3, 205, 132, 218, 116, 101, 170, 9, 53, 170, 120, 86,
  39, 15, 70, 33, 172, 38, 220, 72, 169, 65, 76, 253, 175, 236, 188, 249, 3, 121, 116, 8, 112, 171, 135, 135,
  185, 232, 19, 31, 101, 92, 217, 132, 120, 75, 117, 178, 12, 105, 70, 28, 117, 215, 67, 17, 18, 160, 255, 63,
  177, 158, 240, 12, 40, 150, 194, 24, 173, 153, 40, 133, 102, 120, 114, 89, 154, 180, 133, 173, 42, 77, 50, 16,
  199, 86, 162, 227, 170, 220, 72, 52, 185, 220, 9, 138, 37, 138, 152, 196, 29, 73, 161, 182, 248, 16, 22, 139,
  93, 125, 42, 184, 73, 61, 209, 183, 48, 139, 211, 189, 118, 225, 252, 131, 146, 114, 195, 245, 122, 84, 114, 70,
  244, 79, 20, 188, 129, 37, 170, 159, 50, 27, 72, 97, 12, 39, 40, 212, 214, 193, 173, 108, 172, 183, 165, 38,
  50, 233, 239, 15, 61, 235, 59, 218, 1, 121, 246, 205, 108, 27, 243, 236, 25, 70, 203, 104, 173, 117, 111, 7,
  204, 179, 105, 192, 219, 160, 103, 173, 107, 182, 89, 119, 59, 84, 9, 65, 158, 77, 160, 233, 136, 116, 175, 11,
  248, 140, 8, 70, 132, 87, 7, 210, 71, 97, 23, 224, 106, 245, 75, 184, 166, 213, 90, 143, 177, 207, 179, 181,
  90, 222, 178, 240, 16, 90, 228, 113, 194, 185, 39, 70, 194, 7, 220, 234, 219, 192, 143, 232, 146, 60, 26, 63
};

const unsigned sotto_tts_diphone_len = 36715;
const unsigned char sotto_tts_diphone[] = {
  83, 84, 84, 49, 1, 34, 188, 0, 50, 50, 25, 15, 25, 10, 20, 10, 20, 15, 30, 10, 30, 10, 20, 10,
  30, 20, 27, 10, 15, 10, 25, 15, 25, 15, 30, 10, 20, 10, 25, 10, 10, 10, 25, 25, 10, 10, 15, 15,
  10, 10, 8, 8, 12, 12, 15, 15, 10, 10, 15, 15, 15, 15, 10, 10, 10, 10, 10, 10, 15, 15, 15, 15,
  10, 10, 15, 15, 15, 15, 15, 15, 15, 15, 10, 10, 10, 10, 10, 10, 15, 15, 15, 15, 254, 191, 255, 191,
  255, 255, 255, 254, 255, 255, 255, 255, 251, 255, 255, 255, 255, 239, 255, 255, 255, 255, 191, 255, 255, 255, 255, 255,
  254, 255, 254, 255, 255, 251, 255, 251, 255, 255, 239, 255, 255, 255, 255, 191, 255, 191, 255, 255, 255, 254, 255, 254,
  255, 255, 251, 255, 255, 255, 255, 239, 255, 255, 255, 255, 191, 255, 191, 255, 255, 255, 254, 255, 254, 15, 0, 128,
  217, 255, 208, 255, 239, 255, 255, 255, 255, 191, 255, 255, 255, 255, 255, 254, 255, 254, 255, 255, 255, 255, 251, 255,
  255, 255, 255, 239, 255, 255, 255, 255, 191, 255, 255, 255, 254, 255, 254, 255, 255, 255, 255, 251, 255, 255, 255, 255,
  239, 255, 255, 255, 255, 191, 255, 255, 255, 255, 255, 254, 255, 255, 255, 255, 251, 255, 255, 255, 255, 239, 255, 255,
  255, 255, 191, 255, 255, 255, 255, 255, 254, 255, 255, 251, 255, 251, 255, 255, 255, 255, 239, 255, 255, 255, 255, 191,
  255, 255, 255, 255, 255, 254, 255, 255, 255, 255, 251, 255, 255, 255, 255, 239, 255, 255, 191, 255, 191, 255, 255, 255,
  255, 255, 254, 239, 255, 63, 0, 0, 128, 255, 247, 0, 0, 0, 255, 255, 255, 191, 255, 255, 255, 254, 255, 254,
  79, 1, 168, 63, 127, 129, 71, 250, 13, 151, 67, 89, 55, 133, 252, 210, 131, 46, 121, 91, 8, 226, 20, 0,
  13, 236, 151, 100, 191, 9, 216, 231, 143, 134, 19, 112, 49, 174, 47, 71, 212, 94, 106, 60, 1, 160, 50, 138,
  94, 151, 11, 62, 73, 43, 97, 25, 60, 24, 225, 198, 9, 128, 66, 156, 199, 49, 215, 128, 245, 88, 47, 203,
  202, 61, 230, 95, 81, 0, 52, 136, 85, 62, 192, 222, 33, 135, 126, 80, 94, 112, 175, 244, 170, 236, 142, 25,
  123, 252, 4, 96, 42, 212, 94, 245, 107, 145, 93, 128, 59, 225, 5, 190, 217, 221, 38, 0, 55, 42, 215, 169,
  126, 173, 190, 143, 12, 75, 155, 130, 34, 207, 116, 1, 120, 217, 84, 52, 242, 58, 75, 15, 154, 97, 119, 134,
  153, 159, 240, 110, 209, 118, 68, 223, 221, 8, 92, 211, 238, 186, 17, 198, 157, 230, 118, 35, 60, 40, 85, 165,
  0, 56, 112, 234, 95, 216, 77, 253, 168, 85, 165, 204, 219, 131, 202, 125, 218, 59, 234, 121, 144, 9, 128, 3,
  197, 9, 35, 95, 28, 0, 7, 160, 194, 166, 202, 130, 243, 83, 0, 0, 151, 94, 47, 237, 250, 20, 142, 188,
  84, 246, 41, 22, 120, 189, 236, 83, 172, 19, 145, 5, 224, 110, 104, 227, 163, 48, 248, 194, 220, 31, 101, 80,
  64, 123, 16, 203, 160, 136, 122, 183, 151, 45, 125, 224, 198, 45, 215, 47, 6, 236, 68, 1, 80, 85, 177, 46,
  60, 140, 1, 108, 116, 84, 58, 160, 136, 155, 176, 52, 170, 18, 54, 162, 19, 0, 133, 156, 229, 98, 189, 97,
  59, 105, 171, 151, 253, 124, 96, 184, 147, 0, 136, 106, 166, 71, 94, 6, 15, 123, 232, 136, 2, 208, 196, 179,
  66, 75, 23, 156, 3, 170, 252, 50, 44, 53, 141, 12, 229, 131, 234, 170, 170, 36, 0, 55, 30, 167, 191, 3,
  28, 26, 90, 46, 146, 0, 180, 200, 83, 26, 67, 4, 51, 153, 84, 74, 2, 224, 127, 157, 131, 249, 207, 116,
  199, 155, 84, 9, 0, 166, 151, 157, 71, 73, 113, 162, 238, 34, 39, 0, 119, 46, 28, 155, 67, 52, 52, 77,
  207, 133, 104, 232, 54, 130, 32, 1, 72, 199, 167, 40, 158, 104, 19, 148, 14, 191, 4, 192, 16, 121, 151, 3,
  158, 161, 83, 37, 196, 18, 0, 13, 42, 26, 63, 144, 36, 108, 21, 149, 73, 0, 74, 92, 210, 172, 162, 17,
  21, 209, 176, 42, 1, 240, 63, 118, 211, 121, 42, 155, 2, 110, 153, 4, 0, 116, 1, 94, 129, 174, 159, 199,
  184, 103, 18, 0, 76, 228, 75, 67, 194, 90, 236, 9, 187, 73, 0, 104, 49, 113, 66, 96, 129, 247, 81, 213,
  37, 1, 240, 189, 11, 116, 217, 122, 48, 128, 37, 231, 4, 160, 156, 13, 221, 29, 148, 6, 205, 3, 6, 32,
  86, 244, 139, 190, 39, 0, 177, 20, 216, 182, 2, 193, 182, 2, 142, 0, 86, 177, 125, 155, 53, 1, 128, 144,
  111, 181, 158, 6, 33, 1, 96, 21, 175, 170, 218, 145, 22, 9, 192, 221, 178, 0, 37, 12, 77, 218, 58, 98,
  38, 0, 82, 135, 100, 57, 251, 250, 68, 141, 14, 244, 65, 95, 228, 48, 42, 1, 120, 167, 13, 161, 170, 25,
  187, 157, 195, 132, 4, 0, 130, 114, 152, 210, 108, 66, 55, 198, 246, 19, 128, 60, 65, 85, 188, 124, 38, 197,
  124, 197, 144, 20, 138, 200, 217, 145, 0, 156, 37, 160, 35, 3, 20, 172, 233, 77, 230, 44, 154, 66, 192, 139,
  112, 148, 188, 216, 173, 79, 39, 90, 218, 248, 175, 74, 47, 170, 235, 175, 141, 104, 5, 160, 29, 248, 152, 33,
  248, 19, 7, 132, 234, 8, 63, 64, 83, 166, 58, 84, 80, 180, 140, 39, 168, 153, 93, 185, 62, 244, 31, 245,
  50, 158, 124, 14, 90, 52, 221, 172, 9, 128, 229, 187, 224, 181, 115, 123, 119, 193, 85, 118, 80, 239, 198, 251,
  207, 93, 142, 213, 69, 187, 203, 146, 182, 139, 118, 87, 171, 103, 23, 237, 174, 210, 209, 43, 218, 175, 248, 124,
  68, 180, 205, 156, 179, 136, 41, 152, 81, 221, 78, 193, 199, 153, 44, 203, 130, 71, 200, 221, 64, 83, 166, 58,
  116, 34, 171, 140, 71, 132, 8, 69, 185, 62, 244, 159, 248, 50, 30, 164, 244, 162, 52, 221, 227, 195, 8, 64,
  187, 210, 184, 59, 32, 116, 235, 43, 101, 237, 233, 214, 151, 238, 152, 78, 211, 45, 38, 206, 1, 177, 155, 247,
  185, 160, 101, 183, 25, 130, 1, 215, 46, 34, 198, 224, 245, 52, 229, 250, 197, 52, 89, 202, 245, 165, 231, 12,
  148, 139, 49, 99, 63, 40, 35, 223, 5, 65, 68, 18, 46, 246, 218, 235, 168, 156, 188, 91, 163, 101, 89, 141,
  7, 210, 137, 114, 34, 158, 75, 119, 52, 229, 20, 58, 84, 76, 202, 210, 200, 241, 241, 149, 149, 58, 116, 154,
  8, 155, 98, 142, 77, 74, 147, 61, 46, 130, 129, 175, 219, 204, 215, 155, 124, 55, 85, 229, 170, 143, 238, 103,
  62, 18, 7, 53, 229, 5, 205, 20, 121, 195, 97, 124, 73, 25, 132, 131, 138, 232, 58, 239, 58, 165, 7, 36,
  222, 245, 174, 29, 60, 132, 166, 140, 150, 33, 67, 67, 89, 90, 51, 96, 216, 114, 8, 209, 59, 34, 225, 101,
  11, 10, 108, 71, 186, 228, 203, 202, 11, 119, 193, 107, 143, 230, 239, 102, 144, 203, 183, 53, 210, 205, 138, 171,
  32, 163, 91, 95, 113, 129, 112, 23, 20, 109, 186, 101, 154, 48, 30, 198, 102, 94, 225, 172, 194, 41, 104, 195,
  197, 84, 51, 152, 118, 43, 180, 204, 113, 181, 201, 190, 212, 142, 229, 156, 117, 20, 163, 60, 62, 155, 168, 35,
  126, 118, 54, 16, 123, 67, 85, 107, 32, 81, 54, 36, 206, 220, 81, 35, 38, 104, 194, 41, 118, 149, 72, 132,
  179, 210, 221, 146, 241, 230, 244, 16, 25, 126, 91, 177, 2, 176, 188, 166, 155, 117, 104, 180, 229, 53, 111, 74,
  169, 92, 28, 219, 130, 67, 135, 44, 206, 226, 71, 138, 145, 96, 208, 60, 124, 92, 117, 241, 48, 198, 254, 236,
  118, 76, 115, 60, 215, 237, 152, 230, 120, 181, 11, 238, 80, 198, 81, 87, 105, 209, 126, 213, 108, 128, 3, 14,
  50, 78, 116, 81, 157, 122, 105, 194, 41, 72, 146, 146, 134, 47, 87, 21, 193, 237, 214, 159, 20, 127, 116, 27,
  148, 103, 153, 141, 166, 75, 254, 38, 53, 78, 150, 252, 224, 201, 85, 162, 201, 86, 12, 226, 48, 153, 133, 115,
  144, 107, 194, 228, 109, 197, 151, 135, 65, 105, 97, 8, 239, 130, 34, 42, 9, 99, 69, 9, 124, 208, 110, 216,
  245, 196, 32, 98, 77, 151, 60, 160, 100, 213, 46, 121, 64, 84, 170, 86, 170, 65, 164, 147, 136, 254, 5, 230,
  2, 176, 74, 8, 16, 58, 48, 202, 166, 16, 49, 105, 153, 253, 175, 232, 182, 61, 235, 23, 98, 98, 160, 179,
  81, 135, 19, 164, 29, 19, 213, 56, 120, 196, 169, 27, 182, 132, 106, 186, 41, 60, 145, 122, 103, 179, 38, 128,
  143, 119, 154, 44, 42, 37, 202, 114, 6, 57, 113, 14, 226, 27, 210, 184, 48, 77, 152, 252, 205, 28, 190, 48,
  30, 216, 145, 158, 93, 52, 148, 151, 194, 186, 168, 88, 10, 235, 140, 132, 65, 29, 156, 24, 237, 226, 193, 133,
  22, 214, 213, 67, 65, 46, 158, 38, 139, 214, 7, 242, 78, 22, 237, 153, 44, 153, 42, 120, 42, 149, 245, 214,
  37, 221, 150, 182, 104, 186, 160, 8, 141, 120, 118, 165, 208, 207, 252, 232, 166, 101, 215, 217, 219, 69, 217, 146,
  69, 145, 166, 75, 190, 210, 68, 87, 182, 190, 64, 210, 190, 33, 213, 164, 229, 223, 24, 75, 204, 41, 241, 105,
  186, 75, 53, 185, 24, 117, 221, 253, 144, 48, 10, 171, 224, 82, 3, 219, 229, 53, 51, 130, 197, 168, 11, 106,
  21, 67, 187, 22, 148, 238, 73, 143, 41, 33, 1, 91, 33, 56, 81, 34, 216, 45, 89, 10, 207, 168, 30, 147,
  52, 189, 145, 40, 59, 234, 102, 77, 224, 171, 158, 45, 38, 142, 155, 45, 107, 86, 184, 183, 22, 243, 44, 34,
  41, 55, 34, 152, 77, 191, 184, 64, 48, 144, 189, 68, 128, 142, 107, 203, 51, 215, 132, 241, 252, 73, 254, 237,
  162, 93, 84, 91, 47, 205, 152, 196, 216, 242, 151, 49, 104, 86, 24, 233, 184, 136, 210, 178, 154, 50, 158, 11,
  150, 162, 229, 142, 151, 85, 236, 194, 82, 176, 44, 169, 75, 27, 146, 17, 148, 161, 209, 26, 220, 58, 65, 19,
  190, 28, 212, 12, 33, 92, 159, 95, 139, 71, 183, 62, 39, 132, 118, 163, 184, 60, 1, 38, 52, 101, 242, 47,
  216, 177, 203, 13, 0, 211, 143, 150, 209, 196, 125, 225, 15, 7, 212, 134, 115, 57, 210, 45, 166, 218, 248, 163,
  171, 20, 97, 48, 124, 215, 84, 140, 117, 238, 154, 110, 86, 133, 179, 96, 221, 217, 26, 17, 96, 179, 89, 148,
  240, 65, 73, 147, 122, 130, 71, 164, 173, 141, 42, 209, 131, 22, 46, 166, 90, 128, 40, 60, 123, 223, 0, 70,
  247, 192, 249, 48, 197, 238, 71, 10, 67, 123, 93, 65, 10, 109, 67, 186, 18, 107, 131, 123, 86, 127, 92, 170,
  177, 95, 10, 94, 8, 238, 101, 21, 61, 174, 93, 66, 171, 121, 188, 204, 45, 171, 243, 56, 112, 21, 180, 156,
  212, 73, 191, 209, 58, 169, 32, 153, 73, 1, 55, 168, 84, 197, 208, 148, 139, 169, 38, 232, 40, 23, 83, 253,
  82, 26, 238, 120, 249, 22, 62, 44, 173, 217, 144, 27, 77, 217, 84, 92, 213, 163, 178, 169, 166, 19, 71, 97,
  135, 6, 32, 52, 194, 87, 136, 74, 134, 209, 116, 155, 137, 23, 173, 237, 102, 240, 67, 228, 218, 149, 0, 99,
  160, 168, 139, 28, 23, 132, 61, 77, 89, 7, 46, 149, 178, 50, 90, 218, 132, 31, 101, 180, 180, 91, 239, 194,
  120, 104, 138, 52, 209, 116, 223, 152, 66, 111, 236, 74, 102, 197, 87, 219, 157, 96, 208, 151, 48, 11, 138, 118,
  196, 55, 77, 121, 65, 47, 194, 134, 242, 127, 62, 164, 6, 101, 83, 142, 223, 84, 194, 166, 152, 43, 46, 143,
  116, 185, 204, 167, 56, 239, 114, 153, 127, 59, 215, 53, 69, 20, 225, 144, 164, 107, 62, 102, 87, 120, 87, 104,
  208, 12, 161, 174, 80, 109, 8, 13, 221, 167, 143, 163, 7, 105, 202, 166, 40, 110, 169, 148, 29, 234, 162, 168,
  15, 243, 206, 119, 219, 210, 229, 141, 16, 144, 165, 166, 219, 172, 52, 145, 101, 247, 94, 212, 65, 198, 46, 151,
  205, 24, 51, 221, 123, 34, 6, 145, 180, 166, 98, 12, 190, 145, 116, 155, 133, 173, 5, 235, 114, 81, 88, 181,
  212, 117, 234, 234, 38, 164, 251, 25, 215, 141, 39, 77, 247, 56, 109, 34, 137, 46, 184, 202, 3, 56, 221, 250,
  138, 97, 61, 187, 60, 216, 75, 188, 140, 132, 27, 120, 0, 54, 13, 55, 240, 0, 44, 19, 182, 132, 81, 16,
  103, 36, 12, 46, 50, 123, 96, 248, 35, 240, 246, 190, 46, 15, 13, 160, 58, 52, 97, 187, 182, 4, 203, 194,
  205, 186, 191, 16, 133, 93, 36, 80, 78, 13, 219, 213, 84, 229, 79, 18, 214, 188, 5, 129, 40, 44, 166, 248,
  219, 126, 184, 100, 169, 120, 173, 240, 83, 136, 19, 188, 52, 97, 29, 184, 156, 84, 194, 41, 0, 29, 168, 117,
  235, 75, 103, 32, 250, 217, 104, 86, 182, 90, 212, 125, 99, 221, 41, 124, 235, 183, 101, 151, 250, 47, 64, 136,
  163, 71, 76, 25, 254, 142, 230, 196, 169, 78, 164, 2, 139, 194, 11, 38, 137, 99, 135, 221, 217, 80, 30, 9,
  47, 40, 121, 176, 35, 182, 183, 174, 214, 48, 154, 135, 246, 15, 41, 77, 119, 1, 62, 134, 185, 110, 214, 161,
  102, 162, 218, 44, 45, 237, 71, 135, 226, 130, 243, 33, 20, 117, 23, 32, 172, 0, 237, 206, 184, 167, 77, 152,
  5, 119, 111, 200, 129, 25, 62, 205, 128, 27, 138, 141, 13, 42, 85, 180, 238, 241, 15, 170, 105, 93, 142, 101,
  44, 15, 186, 111, 18, 12, 176, 103, 223, 212, 152, 255, 203, 54, 195, 58, 104, 87, 213, 204, 211, 125, 90, 8,
  97, 113, 85, 41, 141, 143, 196, 144, 57, 154, 240, 155, 4, 138, 96, 221, 227, 218, 73, 13, 181, 35, 38, 21,
  252, 56, 165, 162, 31, 87, 161, 201, 38, 248, 111, 108, 217, 181, 43, 86, 81, 94, 26, 160, 158, 36, 209, 209,
  125, 97, 6, 68, 146, 236, 113, 45, 78, 241, 206, 102, 131, 153, 55, 89, 35, 96, 115, 166, 64, 6, 40, 166,
  242, 33, 9, 235, 16, 224, 208, 24, 198, 115, 193, 242, 55, 188, 76, 58, 59, 98, 88, 43, 145, 217, 166, 137,
  180, 228, 162, 243, 5, 225, 180, 10, 109, 38, 194, 198, 105, 186, 24, 214, 100, 19, 160, 65, 215, 202, 74, 222,
  219, 38, 81, 253, 31, 84, 14, 184, 42, 26, 127, 2, 127, 20, 211, 3, 18, 9, 163, 172, 77, 233, 125, 237,
  85, 255, 235, 90, 166, 170, 155, 119, 241, 151, 69, 171, 107, 106, 213, 108, 90, 200, 224, 164, 153, 228, 100, 10,
  144, 187, 168, 251, 38, 174, 19, 76, 23, 28, 62, 134, 173, 239, 132, 146, 149, 237, 196, 44, 252, 186, 156, 49,
  109, 52, 209, 186, 212, 116, 185, 48, 234, 104, 234, 238, 112, 221, 232, 215, 45, 233, 88, 242, 160, 27, 168, 27,
  197, 65, 55, 80, 241, 235, 37, 163, 238, 255, 20, 73, 25, 89, 112, 107, 29, 246, 170, 132, 214, 150, 54, 56,
  243, 220, 35, 153, 130, 41, 36, 22, 223, 65, 210, 244, 70, 198, 171, 166, 251, 159, 177, 100, 75, 151, 80, 165,
  151, 99, 106, 158, 36, 199, 80, 80, 247, 65, 112, 41, 136, 96, 184, 202, 173, 25, 117, 151, 62, 251, 173, 233,
  30, 95, 51, 164, 178, 93, 208, 139, 52, 12, 106, 55, 176, 109, 59, 206, 110, 251, 220, 110, 148, 42, 184, 29,
  173, 70, 93, 201, 167, 126, 145, 178, 89, 241, 43, 123, 86, 71, 244, 210, 128, 127, 230, 169, 248, 114, 134, 146,
  106, 175, 176, 144, 226, 95, 224, 235, 94, 77, 87, 135, 136, 2, 149, 174, 14, 92, 150, 2, 221, 9, 204, 249,
  105, 135, 19, 96, 82, 153, 144, 170, 42, 153, 160, 162, 233, 42, 5, 34, 9, 23, 6, 165, 219, 18, 62, 172,
  28, 1, 193, 85, 87, 29, 51, 42, 126, 146, 110, 51, 66, 3, 63, 93, 83, 218, 58, 54, 178, 235, 143, 48,
  8, 84, 127, 164, 138, 54, 52, 234, 46, 240, 14, 72, 218, 5, 183, 255, 224, 170, 91, 33, 184, 170, 127, 53,
  139, 116, 57, 179, 221, 19, 37, 69, 238, 32, 81, 179, 16, 34, 106, 202, 111, 96, 20, 240, 150, 117, 34, 40,
  56, 11, 11, 186, 224, 180, 140, 221, 237, 40, 76, 6, 73, 226, 47, 32, 105, 81, 52, 43, 86, 111, 4, 101,
  253, 19, 71, 195, 70, 107, 189, 86, 31, 117, 214, 192, 130, 146, 0, 22, 12, 254, 35, 169, 41, 131, 234, 27,
  26, 86, 6, 213, 87, 96, 176, 12, 10, 52, 3, 75, 24, 15, 174, 187, 242, 112, 125, 108, 161, 254, 52, 101,
  75, 31, 26, 88, 203, 150, 62, 12, 10, 151, 235, 75, 87, 57, 47, 131, 167, 41, 165, 50, 82, 6, 207, 73,
  100, 164, 12, 190, 216, 82, 71, 249, 191, 128, 166, 16, 154, 50, 85, 53, 20, 112, 229, 16, 162, 47, 230, 202,
  33, 244, 220, 170, 148, 241, 128, 186, 182, 31, 41, 87, 112, 28, 237, 89, 174, 239, 233, 97, 173, 140, 170, 35,
  159, 161, 68, 57, 47, 45, 104, 132, 114, 134, 13, 130, 94, 35, 221, 10, 78, 45, 99, 187, 21, 86, 61, 176,
  116, 145, 123, 138, 12, 39, 73, 3, 45, 217, 181, 83, 102, 116, 165, 83, 162, 252, 52, 71, 42, 82, 249, 169,
  145, 215, 35, 137, 174, 95, 136, 250, 229, 93, 167, 173, 119, 142, 105, 202, 21, 28, 51, 252, 149, 43, 60, 85,
  204, 42, 219, 141, 110, 236, 217, 253, 92, 43, 135, 189, 166, 203, 206, 105, 193, 104, 55, 149, 41, 73, 194, 110,
  220, 201, 51, 180, 93, 28, 5, 40, 224, 179, 147, 55, 3, 185, 141, 132, 139, 137, 179, 180, 12, 83, 29, 106,
  41, 31, 230, 209, 93, 10, 84, 162, 171, 167, 251, 155, 119, 214, 210, 216, 231, 168, 145, 238, 132, 178, 184, 233,
  97, 80, 68, 177, 17, 186, 60, 196, 23, 216, 142, 132, 179, 116, 199, 102, 13, 103, 73, 208, 161, 28, 206, 162,
  245, 68, 190, 166, 92, 108, 227, 153, 122, 185, 210, 56, 215, 134, 116, 49, 7, 183, 44, 101, 88, 179, 148, 101,
  195, 226, 195, 86, 101, 141, 132, 201, 123, 104, 77, 181, 242, 80, 141, 203, 118, 179, 244, 143, 72, 166, 38, 43,
  8, 85, 135, 201, 53, 79, 95, 1, 19, 214, 8, 254, 17, 208, 64, 206, 91, 42, 105, 137, 85, 18, 101, 201,
  208, 132, 255, 63, 143, 246, 12, 255, 47, 108, 12, 219, 173, 160, 206, 214, 208, 232, 112, 48, 207, 210, 72, 25,
  252, 194, 106, 21, 113, 22, 106, 29, 158, 75, 179, 11, 1, 213, 72, 186, 82, 214, 110, 201, 92, 169, 38, 120,
  16, 135, 105, 208, 150, 174, 15, 203, 30, 250, 68, 140, 164, 11, 190, 151, 217, 93, 182, 208, 27, 160, 227, 170,
  150, 199, 173, 229, 78, 248, 162, 108, 90, 71, 186, 94, 118, 58, 104, 101, 211, 26, 36, 62, 143, 54, 20, 203,
  243, 141, 148, 61, 78, 83, 74, 35, 251, 204, 93, 253, 71, 118, 250, 27, 96, 44, 103, 163, 123, 36, 59, 73,
  232, 186, 108, 217, 142, 103, 223, 20, 50, 19, 193, 152, 101, 236, 33, 130, 137, 254, 81, 68, 210, 77, 158, 0,
  208, 73, 153, 22, 136, 195, 42, 103, 182, 63, 152, 29, 156, 166, 11, 55, 91, 52, 93, 52, 188, 132, 178, 195,
  24, 144, 113, 150, 134, 49, 4, 166, 74, 238, 190, 67, 118, 199, 68, 211, 5, 117, 202, 0, 52, 11, 10, 13,
  113, 118, 54, 45, 70, 167, 190, 172, 159, 166, 235, 118, 35, 225, 10, 95, 51, 26, 194, 130, 216, 34, 200, 119,
  177, 233, 1, 158, 170, 233, 130, 167, 128, 94, 208, 189, 112, 105, 139, 184, 155, 248, 68, 169, 127, 55, 177, 116,
  8, 131, 46, 202, 103, 89, 23, 70, 221, 250, 113, 144, 171, 178, 224, 23, 230, 123, 61, 235, 247, 2, 22, 5,
  81, 29, 229, 168, 71, 105, 128, 245, 241, 156, 83, 91, 116, 95, 57, 73, 55, 134, 25, 158, 171, 110, 4, 98,
  17, 180, 221, 8, 62, 36, 203, 187, 17, 108, 71, 136, 214, 116, 193, 235, 142, 20, 173, 78, 16, 102, 190, 166,
  204, 67, 67, 82, 21, 103, 243, 178, 217, 21, 76, 83, 247, 176, 122, 163, 236, 113, 55, 61, 108, 213, 227, 95,
  180, 107, 155, 38, 141, 99, 31, 35, 207, 158, 185, 38, 64, 130, 81, 32, 103, 71, 4, 195, 150, 100, 169, 166,
  252, 255, 249, 53, 110, 248, 191, 244, 62, 85, 108, 208, 170, 66, 7, 68, 191, 33, 233, 10, 88, 74, 109, 47,
  205, 211, 100, 103, 67, 15, 100, 139, 18, 18, 112, 192, 2, 203, 195, 188, 148, 22, 35, 185, 116, 4, 58, 73,
  186, 62, 24, 190, 67, 49, 168, 224, 157, 35, 79, 113, 111, 124, 195, 126, 107, 9, 133, 165, 142, 148, 65, 24,
  68, 175, 47, 243, 16, 126, 161, 30, 126, 7, 22, 16, 87, 162, 12, 185, 218, 75, 106, 121, 253, 50, 158, 243,
  154, 112, 150, 106, 82, 72, 221, 44, 221, 112, 231, 178, 89, 164, 119, 170, 24, 243, 32, 128, 245, 36, 137, 10,
  90, 26, 85, 19, 190, 248, 223, 54, 60, 140, 173, 239, 171, 165, 183, 81, 137, 173, 3, 233, 110, 254, 184, 238,
  74, 193, 41, 121, 252, 172, 166, 120, 112, 33, 16, 54, 241, 80, 182, 216, 185, 145, 23, 107, 47, 236, 171, 47,
  16, 65, 120, 103, 205, 224, 155, 31, 224, 79, 71, 247, 197, 154, 110, 3, 176, 117, 162, 221, 16, 49, 144, 160,
  187, 245, 223, 73, 210, 118, 201, 11, 23, 113, 245, 130, 247, 238, 59, 71, 211, 229, 113, 9, 247, 46, 204, 67,
  43, 252, 124, 24, 20, 237, 8, 176, 238, 75, 132, 14, 53, 71, 93, 80, 142, 165, 202, 186, 120, 22, 20, 80,
  73, 241, 176, 54, 3, 59, 226, 17, 7, 104, 32, 172, 31, 231, 141, 72, 9, 190, 87, 71, 170, 21, 124, 210,
  129, 72, 154, 48, 85, 142, 199, 106, 225, 16, 49, 228, 227, 195, 181, 255, 63, 91, 134, 235, 115, 36, 134, 45,
  233, 146, 247, 96, 217, 213, 173, 175, 24, 189, 180, 11, 30, 139, 101, 108, 87, 178, 197, 30, 227, 238, 113, 154,
  29, 31, 52, 221, 6, 188, 164, 64, 194, 160, 116, 59, 130, 134, 43, 232, 238, 180, 233, 242, 49, 163, 231, 73,
  211, 141, 114, 32, 170, 54, 28, 197, 12, 3, 67, 152, 7, 79, 39, 248, 240, 132, 229, 242, 158, 36, 221, 119,
  4, 96, 91, 194, 246, 89, 114, 50, 135, 237, 7, 204, 25, 8, 31, 253, 115, 219, 75, 83, 110, 176, 36, 172,
  183, 92, 223, 86, 228, 64, 57, 239, 162, 129, 212, 176, 121, 134, 171, 77, 72, 93, 242, 150, 84, 227, 186, 41,
  118, 1, 151, 85, 13, 195, 4, 87, 149, 238, 83, 4, 45, 35, 69, 132, 32, 131, 212, 202, 101, 243, 236, 81,
  87, 47, 79, 73, 214, 46, 23, 241, 184, 229, 53, 97, 30, 221, 35, 50, 195, 19, 48, 206, 27, 117, 217, 17,
  32, 218, 233, 198, 29, 217, 158, 159, 93, 143, 55, 25, 148, 38, 220, 0, 38, 164, 124, 184, 1, 76, 200, 228,
  48, 170, 145, 14, 180, 225, 248, 149, 208, 29, 70, 186, 60, 106, 217, 236, 119, 121, 104, 133, 88, 237, 34, 14,
  206, 12, 58, 18, 230, 81, 105, 181, 33, 204, 99, 201, 117, 125, 151, 7, 179, 137, 12, 163, 46, 30, 134, 232,
  77, 221, 250, 216, 44, 84, 186, 245, 177, 89, 132, 116, 65, 125, 226, 242, 234, 130, 223, 149, 240, 209, 173, 192,
  124, 147, 221, 166, 219, 129, 93, 153, 94, 87, 46, 242, 27, 171, 46, 172, 237, 69, 17, 89, 150, 49, 34, 50,
  171, 69, 69, 180, 53, 72, 115, 31, 232, 254, 174, 9, 167, 216, 85, 194, 23, 174, 175, 61, 113, 176, 91, 31,
  215, 132, 172, 113, 5, 107, 37, 126, 154, 210, 73, 179, 44, 53, 97, 16, 30, 10, 104, 189, 216, 204, 100, 205,
  241, 26, 89, 96, 6, 160, 53, 145, 18, 9, 138, 4, 163, 173, 180, 1, 45, 203, 44, 120, 169, 119, 54, 197,
  46, 222, 171, 108, 10, 17, 188, 87, 213, 227, 125, 39, 231, 170, 255, 165, 15, 88, 85, 253, 70, 181, 60, 55,
  250, 13, 13, 127, 188, 99, 242, 21, 152, 219, 168, 75, 190, 80, 110, 71, 183, 35, 46, 169, 187, 110, 125, 48,
  12, 59, 217, 44, 45, 175, 231, 140, 123, 113, 62, 139, 163, 194, 123, 164, 119, 54, 234, 146, 247, 225, 177, 220,
  133, 116, 211, 20, 53, 27, 31, 33, 194, 170, 210, 82, 16, 200, 22, 152, 84, 53, 182, 120, 40, 54, 196, 234,
  246, 140, 170, 228, 243, 120, 72, 72, 201, 91, 162, 42, 87, 214, 47, 128, 126, 99, 36, 108, 170, 128, 228, 38,
  238, 219, 131, 53, 139, 41, 3, 119, 190, 162, 46, 168, 85, 29, 167, 89, 242, 59, 209, 9, 179, 132, 4, 40,
  198, 87, 77, 58, 132, 220, 57, 86, 143, 170, 174, 58, 210, 205, 186, 216, 166, 52, 91, 161, 36, 32, 203, 113,
  45, 46, 158, 48, 18, 109, 104, 122, 192, 252, 200, 176, 43, 54, 207, 71, 94, 152, 25, 63, 80, 148, 236, 228,
  19, 173, 233, 162, 26, 9, 33, 219, 141, 79, 14, 48, 43, 140, 42, 240, 13, 111, 24, 21, 203, 31, 173, 174,
  86, 98, 226, 94, 69, 93, 60, 140, 129, 171, 178, 120, 24, 227, 176, 101, 65, 17, 234, 108, 168, 134, 229, 170,
  42, 155, 69, 249, 24, 214, 142, 166, 11, 138, 208, 136, 72, 23, 45, 169, 157, 112, 173, 82, 183, 220, 5, 213,
  66, 114, 139, 238, 106, 186, 160, 182, 254, 64, 117, 165, 36, 112, 106, 203, 74, 193, 229, 52, 151, 189, 64, 171,
  244, 40, 27, 251, 25, 159, 120, 77, 184, 65, 55, 7, 214, 112, 131, 193, 236, 241, 214, 115, 237, 183, 226, 104,
  247, 87, 34, 132, 160, 138, 17, 83, 129, 55, 170, 122, 221, 130, 5, 86, 61, 70, 31, 157, 161, 122, 20, 121,
  102, 171, 52, 14, 235, 76, 10, 99, 251, 130, 230, 221, 198, 246, 159, 37, 143, 140, 178, 29, 113, 145, 66, 87,
  67, 7, 41, 48, 112, 134, 55, 58, 185, 133, 243, 255, 88, 56, 153, 116, 87, 148, 90, 30, 136, 74, 50, 28,
  248, 163, 46, 30, 134, 8, 247, 221, 250, 96, 58, 238, 179, 179, 5, 96, 109, 76, 159, 236, 87, 29, 96, 110,
  77, 194, 232, 76, 4, 83, 233, 183, 131, 88, 5, 195, 173, 29, 77, 152, 252, 77, 109, 129, 46, 249, 155, 57,
  128, 213, 172, 139, 11, 100, 121, 74, 9, 44, 167, 22, 133, 241, 48, 118, 100, 238, 118, 20, 0, 156, 165, 165,
  138, 13, 98, 2, 73, 72, 192, 234, 25, 73, 114, 144, 86, 7, 163, 112, 131, 129, 147, 119, 97, 60, 34, 34,
  79, 195, 84, 187, 147, 30, 105, 121, 168, 198, 145, 117, 138, 35, 134, 64, 52, 52, 73, 76, 238, 168, 166, 91,
  219, 223, 192, 78, 23, 18, 39, 101, 245, 44, 238, 220, 230, 147, 85, 6, 196, 156, 236, 163, 12, 186, 185, 227,
  22, 133, 165, 137, 99, 106, 12, 231, 165, 113, 108, 25, 70, 52, 152, 57, 183, 27, 55, 202, 60, 83, 55, 110,
  110, 161, 236, 154, 114, 253, 124, 93, 31, 225, 250, 249, 26, 26, 194, 89, 104, 119, 156, 75, 27, 1, 31, 84,
  165, 137, 114, 207, 131, 89, 19, 158, 192, 92, 202, 40, 156, 165, 91, 1, 75, 152, 157, 31, 203, 114, 237, 15,
  15, 60, 58, 78, 193, 156, 108, 67, 104, 194, 104, 251, 134, 26, 133, 151, 121, 10, 70, 240, 106, 181, 219, 90,
  10, 88, 230, 227, 134, 41, 167, 219, 224, 82, 187, 104, 55, 190, 142, 186, 192, 44, 6, 199, 84, 2, 89, 52,
  141, 254, 65, 187, 241, 145, 223, 200, 116, 165, 248, 152, 118, 232, 46, 59, 17, 97, 217, 149, 226, 99, 222, 166,
  11, 234, 197, 15, 203, 72, 23, 148, 110, 186, 144, 48, 164, 170, 201, 171, 225, 250, 30, 176, 15, 70, 194, 13,
  120, 41, 239, 132, 33, 85, 53, 207, 13, 215, 15, 26, 193, 79, 19, 6, 165, 197, 5, 54, 76, 190, 95, 48,
  88, 184, 193, 165, 7, 159, 112, 131, 75, 78, 32, 89, 221, 16, 85, 17, 92, 179, 241, 103, 35, 8, 57, 227,
  95, 130, 120, 129, 225, 129, 231, 72, 64, 169, 95, 196, 227, 31, 83, 164, 198, 151, 15, 142, 205, 36, 254, 6,
  109, 84, 91, 215, 27, 221, 5, 247, 112, 25, 145, 194, 104, 53, 1, 22, 132, 151, 121, 122, 248, 232, 134, 16,
  124, 145, 110, 93, 118, 217, 41, 235, 137, 7, 112, 163, 3, 181, 20, 3, 100, 148, 46, 120, 108, 182, 44, 93,
  105, 113, 34, 180, 108, 202, 13, 192, 222, 88, 134, 3, 190, 152, 149, 15, 163, 26, 43, 97, 90, 174, 47, 64,
  218, 176, 28, 143, 246, 16, 64, 24, 185, 220, 249, 134, 154, 238, 135, 84, 22, 171, 97, 88, 189, 105, 154, 194,
  176, 202, 68, 40, 133, 191, 39, 138, 216, 234, 70, 136, 17, 65, 123, 20, 198, 19, 180, 53, 176, 187, 44, 239,
  180, 201, 116, 25, 123, 109, 33, 220, 213, 64, 142, 184, 164, 1, 180, 143, 101, 159, 134, 24, 40, 254, 117, 163,
  29, 8, 176, 60, 42, 227, 193, 37, 64, 90, 142, 159, 38, 42, 48, 28, 48, 236, 0, 20, 53, 254, 114, 21,
  207, 105, 240, 244, 50, 126, 221, 143, 60, 205, 62, 186, 159, 3, 147, 68, 146, 116, 179, 94, 110, 90, 237, 42,
  237, 37, 12, 213, 245, 247, 134, 162, 189, 107, 97, 177, 132, 60, 77, 24, 92, 101, 155, 240, 112, 125, 233, 8,
  132, 97, 170, 54, 34, 230, 195, 60, 132, 215, 67, 142, 132, 65, 233, 206, 84, 9, 67, 170, 106, 94, 208, 141,
  114, 32, 106, 213, 168, 139, 56, 56, 243, 101, 215, 18, 198, 130, 229, 48, 15, 15, 243, 94, 93, 30, 127, 136,
  228, 187, 53, 110, 36, 159, 103, 187, 185, 183, 196, 163, 233, 166, 8, 170, 130, 219, 5, 117, 223, 229, 180, 91,
  27, 100, 39, 91, 23, 148, 30, 121, 84, 155, 114, 125, 237, 117, 145, 101, 84, 182, 168, 112, 194, 138, 249, 100,
  201, 135, 237, 83, 84, 86, 9, 195, 122, 241, 122, 23, 14, 148, 44, 224, 192, 168, 91, 95, 246, 132, 70, 183,
  126, 59, 110, 208, 110, 124, 4, 183, 32, 89, 173, 245, 162, 13, 148, 54, 68, 240, 228, 194, 92, 41, 167, 8,
  51, 234, 214, 15, 137, 158, 222, 165, 202, 80, 98, 116, 171, 7, 191, 109, 32, 76, 92, 116, 232, 114, 152, 134,
  5, 75, 164, 196, 173, 90, 111, 111, 174, 186, 104, 25, 78, 0, 116, 65, 21, 36, 176, 236, 130, 10, 62, 98,
  222, 165, 186, 249, 197, 167, 27, 150, 131, 228, 106, 215, 74, 225, 121, 45, 231, 160, 242, 198, 33, 52, 97, 180,
  144, 154, 228, 195, 203, 96, 153, 133, 116, 151, 137, 16, 177, 51, 166, 243, 35, 140, 96, 84, 174, 47, 144, 212,
  178, 140, 106, 41, 197, 178, 88, 235, 98, 115, 44, 164, 195, 127, 19, 42, 52, 22, 1, 58, 81, 88, 26, 226,
  81, 72, 27, 133, 209, 146, 146, 57, 10, 83, 53, 8, 141, 215, 213, 10, 19, 34, 80, 91, 131, 124, 180, 181,
  83, 203, 138, 58, 79, 150, 184, 24, 173, 133, 52, 97, 60, 65, 85, 224, 187, 90, 185, 162, 123, 88, 211, 14,
  6, 75, 7, 6, 227, 99, 118, 85, 19, 70, 75, 251, 110, 75, 108, 105, 231, 245, 208, 21, 27, 115, 201, 59,
  160, 73, 216, 48, 250, 200, 169, 112, 41, 198, 141, 194, 245, 181, 59, 77, 132, 27, 192, 60, 16, 208, 202, 14,
  46, 216, 64, 171, 97, 205, 73, 31, 3, 14, 109, 138, 55, 206, 247, 102, 236, 25, 180, 48, 90, 218, 50, 62,
  97, 60, 184, 90, 207, 194, 241, 61, 8, 90, 118, 227, 207, 118, 245, 232, 106, 37, 82, 139, 211, 213, 154, 178,
  47, 171, 171, 117, 91, 157, 87, 86, 43, 153, 154, 221, 162, 48, 90, 90, 150, 240, 225, 101, 128, 17, 170, 194,
  203, 120, 169, 198, 103, 23, 34, 107, 196, 235, 214, 120, 208, 161, 82, 147, 69, 139, 203, 204, 63, 11, 74, 230,
  107, 111, 22, 212, 121, 252, 176, 108, 133, 160, 34, 71, 217, 37, 33, 113, 157, 106, 202, 228, 203, 230, 148, 151,
  169, 230, 4, 118, 18, 107, 149, 62, 185, 250, 228, 4, 175, 12, 14, 182, 247, 5, 96, 213, 72, 118, 174, 235,
  232, 231, 110, 34, 120, 71, 222, 93, 88, 162, 91, 59, 140, 186, 160, 156, 61, 195, 119, 169, 110, 126, 246, 201,
  134, 61, 144, 93, 38, 85, 223, 10, 94, 5, 118, 227, 204, 9, 46, 72, 147, 40, 177, 20, 163, 238, 50, 88,
  145, 182, 93, 170, 180, 14, 69, 183, 130, 4, 64, 80, 66, 183, 10, 189, 70, 97, 130, 169, 52, 142, 133, 172,
  114, 129, 95, 198, 166, 155, 130, 151, 45, 115, 22, 84, 112, 39, 27, 107, 125, 92, 224, 236, 200, 44, 166, 224,
  94, 88, 89, 56, 178, 125, 145, 28, 72, 125, 57, 171, 233, 130, 90, 37, 211, 158, 197, 19, 26, 216, 175, 170,
  53, 137, 63, 247, 208, 70, 247, 34, 39, 212, 141, 167, 189, 89, 70, 229, 16, 192, 1, 93, 203, 241, 151, 135,
  89, 133, 3, 106, 51, 176, 180, 190, 123, 83, 4, 43, 21, 39, 189, 115, 245, 152, 231, 196, 106, 181, 85, 23,
  84, 65, 17, 216, 46, 168, 173, 209, 59, 89, 84, 188, 222, 114, 179, 24, 130, 95, 144, 86, 87, 161, 125, 48,
  104, 198, 22, 213, 122, 68, 147, 5, 133, 74, 64, 61, 11, 170, 168, 138, 108, 246, 17, 51, 51, 209, 236, 25,
  171, 184, 226, 69, 221, 250, 103, 240, 175, 186, 245, 113, 249, 246, 117, 195, 126, 192, 244, 202, 18, 14, 114, 187,
  250, 171, 23, 69, 83, 189, 166, 156, 181, 44, 233, 86, 217, 210, 135, 35, 129, 114, 141, 15, 122, 10, 222, 41,
  154, 232, 101, 158, 103, 131, 134, 29, 156, 85, 19, 96, 181, 196, 170, 114, 153, 223, 241, 17, 229, 162, 60, 10,
  164, 105, 33, 230, 40, 93, 114, 178, 186, 236, 41, 223, 100, 231, 3, 237, 128, 207, 252, 120, 110, 110, 194, 166,
  28, 35, 52, 114, 77, 37, 32, 106, 128, 154, 50, 85, 46, 196, 68, 206, 39, 189, 53, 10, 126, 137, 67, 69,
  23, 124, 30, 124, 137, 46, 40, 224, 236, 94, 74, 89, 62, 60, 42, 231, 178, 159, 177, 226, 4, 90, 215, 79,
  163, 251, 115, 146, 26, 200, 183, 20, 245, 110, 138, 123, 180, 26, 141, 103, 107, 121, 246, 179, 181, 58, 210, 44,
  19, 255, 102, 42, 217, 207, 54, 121, 158, 171, 92, 42, 206, 114, 26, 117, 237, 118, 87, 133, 237, 154, 210, 228,
  82, 127, 253, 76, 195, 169, 62, 106, 10, 35, 208, 146, 243, 227, 113, 224, 228, 43, 248, 164, 158, 47, 88, 93,
  112, 190, 41, 93, 187, 118, 203, 150, 185, 117, 77, 105, 227, 60, 214, 58, 109, 61, 14, 246, 156, 222, 154, 211,
  115, 169, 95, 169, 44, 88, 53, 5, 47, 169, 178, 46, 158, 5, 5, 241, 54, 225, 255, 124, 208, 96, 195, 118,
  55, 242, 115, 133, 17, 41, 10, 88, 14, 35, 98, 78, 117, 31, 14, 202, 51, 231, 55, 188, 96, 45, 58, 203,
  77, 151, 11, 141, 135, 143, 172, 169, 117, 46, 245, 76, 187, 235, 142, 203, 153, 35, 236, 243, 147, 94, 221, 220,
  51, 159, 200, 186, 185, 103, 172, 209, 93, 96, 93, 116, 213, 40, 44, 249, 211, 11, 72, 247, 138, 14, 108, 245,
  46, 239, 197, 146, 167, 93, 129, 62, 101, 84, 178, 2, 81, 229, 177, 102, 45, 190, 217, 42, 63, 234, 54, 99,
  39, 130, 216, 77, 197, 158, 78, 164, 59, 198, 234, 41, 124, 119, 204, 171, 9, 141, 238, 24, 66, 175, 199, 217,
  167, 103, 208, 66, 178, 79, 165, 223, 178, 40, 117, 37, 131, 235, 225, 203, 154, 122, 76, 231, 95, 253, 92, 43,
  45, 94, 170, 215, 143, 36, 191, 244, 243, 102, 198, 191, 234, 231, 89, 69, 75, 217, 234, 209, 95, 89, 178, 56,
  154, 190, 86, 118, 113, 52, 125, 173, 204, 86, 143, 30, 221, 88, 148, 77, 176, 243, 161, 36, 107, 234, 12, 17,
  106, 246, 243, 102, 158, 248, 108, 117, 154, 184, 115, 213, 207, 162, 18, 230, 109, 194, 210, 28, 162, 135, 117, 93,
  232, 178, 69, 232, 90, 236, 238, 192, 210, 229, 77, 6, 240, 40, 251, 35, 74, 89, 124, 245, 71, 224, 104, 121,
  155, 176, 67, 3, 137, 91, 97, 83, 88, 86, 241, 186, 209, 152, 227, 238, 118, 45, 14, 133, 71, 236, 42, 117,
  56, 187, 218, 85, 218, 204, 233, 138, 166, 124, 188, 47, 1, 91, 249, 191, 8, 138, 210, 50, 34, 224, 67, 241,
  97, 46, 48, 202, 66, 140, 178, 205, 186, 3, 167, 102, 185, 16, 229, 209, 200, 114, 17, 81, 133, 151, 53, 56,
  204, 233, 45, 107, 69, 58, 145, 125, 22, 125, 238, 136, 82, 154, 110, 130, 160, 173, 31, 93, 46, 181, 148, 167,
  187, 143, 183, 245, 27, 103, 177, 213, 42, 45, 181, 9, 135, 193, 197, 19, 219, 69, 36, 145, 38, 179, 107, 126,
  51, 103, 64, 215, 124, 76, 192, 187, 174, 80, 17, 104, 231, 217, 167, 246, 238, 236, 140, 202, 118, 203, 170, 143,
  150, 3, 172, 51, 198, 43, 107, 134, 25, 72, 230, 77, 151, 136, 74, 203, 138, 73, 20, 16, 200, 17, 147, 168,
  86, 51, 154, 44, 151, 205, 46, 53, 215, 207, 131, 111, 150, 104, 175, 156, 51, 156, 19, 73, 4, 84, 29, 162,
  9, 75, 118, 72, 204, 23, 70, 228, 11, 1, 62, 108, 138, 230, 68, 174, 245, 149, 205, 64, 21, 154, 112, 2,
  17, 61, 150, 97, 46, 64, 51, 204, 179, 252, 67, 166, 42, 26, 33, 28, 96, 71, 172, 9, 219, 213, 84, 30,
  248, 149, 104, 67, 53, 21, 232, 31, 220, 43, 10, 141, 133, 129, 116, 78, 148, 66, 155, 202, 115, 70, 97, 187,
  10, 17, 116, 194, 166, 66, 219, 3, 120, 125, 66, 81, 133, 149, 66, 168, 17, 121, 199, 131, 208, 87, 62, 21,
  183, 199, 14, 160, 81, 81, 88, 242, 54, 246, 166, 176, 68, 3, 183, 91, 222, 78, 155, 195, 88, 165, 188, 79,
  128, 91, 12, 21, 98, 121, 48, 40, 201, 174, 201, 124, 27, 174, 229, 210, 21, 158, 31, 200, 193, 27, 240, 41,
  147, 196, 25, 85, 120, 38, 24, 150, 147, 14, 70, 221, 53, 88, 222, 224, 187, 166, 112, 245, 110, 72, 45, 20,
  40, 197, 163, 197, 78, 90, 96, 69, 25, 185, 185, 210, 1, 38, 111, 195, 167, 66, 81, 55, 193, 1, 87, 144,
  112, 24, 92, 200, 203, 225, 10, 142, 177, 211, 195, 245, 89, 147, 246, 118, 33, 45, 205, 45, 161, 233, 62, 14,
  108, 249, 209, 245, 31, 89, 57, 188, 59, 8, 105, 209, 71, 23, 229, 198, 48, 50, 163, 236, 26, 40, 101, 158,
  89, 46, 181, 2, 55, 170, 159, 69, 81, 105, 84, 11, 155, 2, 190, 175, 98, 178, 141, 43, 26, 45, 108, 22,
  247, 220, 168, 124, 197, 142, 36, 64, 216, 84, 223, 12, 249, 47, 34, 129, 198, 70, 199, 116, 93, 206, 152, 86,
  233, 12, 184, 28, 125, 44, 37, 91, 238, 53, 42, 155, 114, 236, 130, 80, 54, 101, 49, 94, 32, 204, 199, 205,
  170, 74, 183, 13, 40, 170, 243, 42, 157, 15, 69, 101, 85, 30, 209, 34, 130, 141, 178, 118, 9, 0, 126, 100,
  157, 226, 164, 8, 191, 62, 186, 176, 0, 64, 187, 55, 16, 252, 10, 69, 75, 179, 147, 2, 72, 83, 247, 100,
  187, 162, 46, 151, 227, 171, 56, 93, 167, 207, 121, 206, 183, 235, 237, 73, 252, 49, 5, 199, 154, 108, 65, 130,
  217, 162, 153, 93, 211, 117, 248, 76, 8, 62, 107, 241, 77, 131, 232, 53, 90, 238, 200, 15, 164, 247, 20, 59,
  1, 44, 135, 133, 133, 102, 140, 194, 166, 128, 183, 150, 133, 45, 250, 238, 220, 18, 123, 23, 152, 69, 170, 204,
  35, 229, 226, 140, 213, 112, 49, 118, 1, 200, 63, 8, 149, 166, 154, 110, 2, 86, 21, 120, 93, 243, 173, 214,
  143, 186, 124, 30, 205, 151, 61, 217, 82, 198, 169, 66, 41, 172, 244, 80, 85, 20, 150, 188, 77, 249, 40, 140,
  104, 176, 177, 103, 216, 10, 237, 159, 187, 238, 57, 198, 174, 7, 213, 85, 210, 37, 183, 138, 186, 205, 106, 1,
  170, 119, 77, 185, 247, 149, 205, 174, 103, 190, 26, 82, 61, 19, 171, 32, 60, 154, 176, 64, 105, 190, 81, 56,
  168, 39, 203, 170, 176, 41, 138, 20, 94, 97, 139, 167, 146, 217, 188, 143, 2, 70, 70, 62, 209, 129, 11, 168,
  135, 173, 237, 86, 110, 95, 83, 70, 36, 48, 96, 175, 204, 197, 61, 187, 87, 249, 145, 86, 21, 121, 47, 67,
  225, 56, 241, 200, 221, 165, 11, 244, 105, 186, 205, 208, 206, 243, 119, 51, 188, 103, 24, 205, 242, 121, 132, 112,
  6, 128, 188, 1, 55, 117, 164, 219, 76, 245, 141, 87, 87, 50, 43, 27, 169, 46, 248, 144, 16, 226, 52, 93,
  68, 20, 184, 189, 186, 136, 40, 112, 123, 117, 237, 118, 163, 192, 233, 6, 213, 134, 62, 56, 18, 206, 27, 114,
  53, 44, 172, 116, 109, 48, 126, 23, 185, 159, 207, 200, 145, 112, 94, 50, 243, 119, 225, 44, 235, 222, 238, 186,
  245, 137, 1, 99, 140, 148, 155, 233, 140, 62, 47, 255, 223, 5, 161, 83, 174, 15, 93, 66, 99, 164, 171, 243,
  12, 160, 104, 184, 89, 96, 238, 183, 48, 162, 231, 243, 33, 35, 221, 102, 191, 194, 48, 187, 136, 40, 76, 160,
  118, 155, 105, 230, 174, 41, 201, 154, 223, 236, 194, 217, 21, 42, 112, 86, 165, 251, 20, 111, 209, 64, 247, 41,
  183, 130, 212, 236, 83, 95, 114, 230, 35, 225, 207, 132, 153, 4, 194, 159, 203, 170, 234, 117, 63, 227, 146, 96,
  31, 9, 155, 194, 146, 195, 25, 254, 220, 13, 182, 181, 251, 25, 43, 69, 32, 77, 215, 212, 70, 73, 217, 238,
  103, 247, 201, 165, 221, 207, 184, 230, 67, 186, 62, 161, 116, 128, 218, 116, 71, 40, 36, 149, 237, 42, 117, 232,
  208, 222, 85, 42, 142, 193, 176, 155, 101, 223, 179, 113, 23, 20, 81, 134, 240, 46, 143, 90, 54, 59, 53, 89,
  46, 181, 148, 107, 178, 92, 54, 51, 79, 86, 249, 108, 92, 141, 151, 198, 237, 251, 42, 224, 180, 96, 38, 45,
  149, 166, 219, 12, 1, 54, 98, 215, 33, 209, 154, 144, 238, 132, 97, 18, 32, 93, 30, 30, 126, 224, 106, 178,
  241, 66, 110, 228, 102, 237, 162, 6, 148, 173, 230, 69, 143, 188, 250, 204, 219, 238, 53, 158, 184, 73, 212, 233,
  56, 73, 88, 76, 71, 101, 246, 112, 87, 51, 59, 163, 225, 167, 124, 4, 66, 186, 37, 69, 227, 77, 140, 132,
  195, 248, 154, 72, 213, 138, 240, 48, 177, 191, 115, 85, 112, 89, 161, 38, 108, 126, 109, 105, 91, 53, 0, 179,
  146, 3, 26, 219, 167, 207, 232, 36, 7, 247, 132, 202, 145, 36, 2, 250, 202, 211, 132, 145, 203, 125, 216, 9,
  219, 237, 187, 245, 236, 13, 208, 125, 2, 79, 42, 145, 125, 152, 14, 77, 248, 63, 119, 224, 59, 239, 108, 188,
  54, 225, 82, 16, 105, 6, 101, 103, 14, 185, 61, 171, 213, 116, 193, 173, 117, 137, 171, 206, 166, 151, 45, 203,
  147, 74, 3, 216, 132, 197, 38, 124, 182, 61, 74, 67, 183, 137, 198, 145, 48, 34, 88, 145, 91, 90, 11, 116,
  64, 13, 150, 16, 22, 219, 254, 210, 220, 70, 236, 45, 144, 35, 69, 60, 195, 237, 73, 65, 150, 187, 251, 130,
  224, 187, 246, 15, 3, 73, 120, 0, 66, 106, 84, 169, 95, 109, 186, 70, 188, 244, 133, 189, 229, 145, 95, 172,
  58, 188, 140, 100, 223, 108, 166, 58, 86, 154, 23, 193, 179, 143, 113, 177, 89, 95, 110, 164, 12, 190, 91, 116,
  67, 153, 170, 230, 89, 137, 240, 59, 182, 8, 189, 35, 217, 10, 8, 85, 137, 179, 126, 80, 247, 240, 103, 253,
  216, 50, 60, 24, 233, 54, 171, 138, 80, 218, 245, 187, 42, 254, 72, 235, 55, 168, 163, 23, 77, 120, 205, 186,
  156, 218, 240, 189, 148, 220, 97, 217, 234, 18, 186, 112, 171, 123, 25, 131, 87, 141, 116, 243, 174, 67, 58, 95,
  78, 32, 86, 131, 207, 217, 180, 207, 223, 129, 166, 139, 188, 166, 107, 92, 87, 104, 136, 82, 193, 174, 208, 60,
  84, 38, 97, 161, 98, 45, 247, 106, 194, 255, 69, 40, 206, 101, 103, 39, 37, 13, 121, 230, 73, 98, 185, 69,
  3, 210, 246, 229, 155, 197, 202, 155, 196, 14, 73, 55, 111, 187, 213, 159, 235, 139, 164, 60, 59, 80, 48, 147,
  138, 34, 144, 96, 14, 236, 88, 210, 116, 131, 138, 14, 115, 203, 230, 85, 18, 192, 246, 220, 196, 254, 45, 27,
  181, 41, 80, 191, 103, 77, 86, 50, 57, 37, 203, 106, 155, 253, 117, 127, 199, 60, 158, 39, 12, 73, 121, 152,
  63, 168, 144, 36, 219, 16, 26, 28, 73, 63, 155, 234, 113, 167, 45, 22, 163, 231, 207, 153, 135, 57, 194, 47,
  77, 120, 211, 186, 121, 164, 112, 3, 15, 150, 172, 97, 229, 218, 38, 115, 195, 171, 192, 106, 157, 141, 148, 77,
  105, 163, 32, 41, 127, 102, 57, 127, 20, 142, 166, 109, 94, 135, 164, 139, 220, 15, 4, 175, 149, 93, 144, 33,
  246, 221, 11, 81, 132, 61, 164, 181, 10, 59, 216, 104, 186, 118, 133, 183, 139, 134, 5, 217, 168, 157, 211, 254,
  16, 254, 179, 72, 21, 220, 139, 199, 239, 172, 218, 62, 106, 43, 69, 52, 16, 188, 202, 78, 103, 160, 7, 20,
  69, 190, 64, 34, 76, 131, 141, 185, 169, 224, 254, 233, 204, 155, 213, 97, 5, 200, 34, 18, 65, 118, 84, 254,
  62, 217, 98, 227, 204, 178, 169, 74, 36, 150, 101, 188, 86, 94, 38, 75, 190, 204, 202, 196, 203, 188, 168, 219,
  168, 204, 52, 249, 90, 118, 153, 209, 86, 8, 40, 233, 182, 167, 233, 98, 216, 125, 10, 59, 171, 168, 123, 93,
  27, 14, 72, 215, 188, 198, 58, 182, 110, 51, 212, 220, 15, 54, 221, 246, 18, 158, 17, 187, 17, 186, 181, 246,
  117, 139, 146, 137, 84, 9, 11, 125, 46, 15, 16, 126, 102, 51, 30, 172, 43, 25, 72, 199, 214, 81, 56, 2,
  243, 175, 240, 240, 64, 216, 128, 136, 82, 150, 165, 0, 229, 143, 142, 58, 93, 178, 10, 135, 251, 244, 173, 181,
  158, 10, 138, 182, 218, 37, 47, 156, 155, 66, 169, 27, 129, 88, 103, 83, 54, 16, 79, 91, 188, 170, 208, 208,
  46, 237, 210, 48, 161, 169, 146, 173, 241, 66, 118, 140, 102, 125, 147, 35, 106, 206, 38, 0, 62, 112, 148, 61,
  158, 254, 4, 47, 235, 251, 255, 216, 121, 22, 188, 90, 102, 79, 157, 108, 132, 7, 4, 69, 217, 64, 218, 32,
  84, 179, 129, 86, 73, 116, 103, 103, 200, 187, 149, 205, 74, 134, 98, 236, 144, 5, 12, 197, 133, 63, 203, 236,
  22, 193, 71, 246, 184, 128, 121, 210, 236, 113, 102, 19, 38, 89, 201, 113, 110, 123, 138, 202, 17, 74, 145, 66,
  134, 191, 199, 67, 83, 13, 195, 18, 74, 120, 94, 22, 58, 169, 115, 52, 124, 189, 101, 87, 184, 81, 56, 70,
  142, 103, 208, 240, 193, 18, 218, 207, 225, 131, 37, 162, 25, 195, 7, 209, 84, 194, 135, 35, 36, 122, 12, 9,
  231, 238, 22, 177, 107, 84, 110, 15, 49, 162, 37, 28, 129, 205, 47, 83, 56, 142, 8, 108, 214, 112, 201, 120,
  59, 108, 225, 84, 108, 170, 78, 187, 92, 24, 37, 107, 21, 133, 227, 196, 45, 155, 11, 199, 41, 27, 105, 24,
  126, 218, 114, 46, 50, 44, 84, 196, 132, 101, 56, 213, 11, 58, 254, 171, 108, 123, 133, 238, 47, 217, 167, 162,
  180, 239, 170, 169, 58, 72, 188, 69, 185, 128, 74, 102, 146, 226, 176, 56, 66, 42, 36, 213, 250, 102, 215, 231,
  83, 55, 188, 8, 77, 56, 208, 31, 132, 211, 112, 32, 146, 243, 216, 225, 24, 58, 233, 238, 194, 74, 115, 155,
  201, 23, 149, 97, 137, 14, 6, 8, 127, 63, 231, 80, 30, 142, 35, 189, 113, 41, 44, 84, 96, 131, 76, 215,
  188, 198, 198, 253, 162, 112, 132, 93, 156, 59, 225, 131, 97, 45, 187, 194, 7, 99, 4, 104, 132, 11, 152, 17,
  126, 14, 119, 94, 130, 126, 88, 84, 142, 83, 154, 218, 176, 28, 231, 76, 157, 123, 88, 197, 129, 14, 190, 176,
  249, 167, 252, 172, 225, 0, 29, 10, 74, 141, 194, 17, 118, 1, 32, 134, 165, 31, 136, 199, 15, 75, 23, 13,
  160, 19, 142, 0, 47, 222, 40, 220, 190, 175, 156, 87, 183, 61, 254, 198, 139, 154, 110, 132, 93, 159, 223, 210,
  93, 15, 84, 240, 140, 16, 22, 137, 58, 189, 32, 116, 127, 85, 97, 164, 195, 89, 154, 124, 212, 125, 186, 155,
  98, 203, 58, 102, 228, 255, 26, 177, 44, 26, 78, 2, 80, 0, 52, 232, 242, 64, 206, 91, 108, 181, 144, 96,
  109, 68, 91, 18, 193, 68, 239, 8, 187, 202, 182, 199, 79, 39, 148, 125, 234, 123, 181, 190, 250, 148, 23, 154,
  73, 212, 78, 200, 8, 72, 39, 100, 173, 57, 7, 202, 37, 105, 90, 189, 118, 16, 30, 8, 29, 209, 132, 85,
  152, 57, 14, 232, 178, 107, 195, 89, 222, 45, 100, 16, 34, 223, 137, 50, 200, 82, 147, 81, 185, 125, 95, 204,
  99, 235, 32, 209, 157, 92, 192, 242, 23, 6, 157, 105, 108, 150, 99, 203, 161, 60, 96, 81, 249, 227, 104, 216,
  18, 205, 103, 212, 13, 84, 105, 34, 53, 251, 52, 175, 165, 108, 180, 172, 153, 140, 114, 39, 132, 31, 15, 158,
  60, 8, 196, 84, 224, 41, 18, 61, 132, 183, 210, 116, 227, 148, 141, 52, 201, 230, 86, 162, 90, 47, 53, 219,
  133, 211, 81, 153, 160, 38, 188, 195, 85, 55, 144, 232, 172, 157, 110, 238, 159, 57, 240, 93, 164, 143, 230, 217,
  179, 118, 164, 14, 218, 58, 233, 58, 143, 111, 29, 66, 215, 101, 59, 15, 220, 250, 31, 7, 161, 166, 219, 94,
  157, 25, 226, 51, 183, 61, 203, 94, 82, 231, 52, 17, 68, 28, 118, 122, 34, 5, 112, 55, 12, 84, 89, 94,
  101, 251, 125, 161, 51, 201, 42, 117, 240, 150, 86, 5, 165, 113, 9, 81, 10, 41, 77, 17, 152, 51, 74, 32,
  58, 56, 161, 214, 90, 42, 234, 70, 173, 161, 79, 7, 139, 186, 42, 180, 77, 251, 119, 115, 219, 156, 102, 233,
  98, 71, 206, 164, 158, 61, 248, 143, 72, 61, 235, 42, 108, 4, 126, 81, 184, 61, 138, 105, 230, 112, 110, 199,
  88, 113, 97, 21, 102, 42, 226, 186, 230, 5, 199, 147, 118, 225, 241, 144, 56, 51, 234, 6, 26, 218, 187, 211,
  141, 227, 254, 216, 201, 250, 61, 209, 5, 2, 15, 101, 75, 192, 52, 78, 226, 232, 48, 138, 56, 85, 90, 6,
  29, 139, 186, 113, 66, 11, 223, 117, 7, 126, 17, 49, 207, 126, 215, 214, 202, 47, 197, 11, 1, 66, 193, 41,
  78, 196, 196, 174, 81, 184, 189, 27, 18, 195, 112, 238, 145, 184, 119, 93, 164, 62, 72, 182, 166, 103, 77, 89,
  184, 19, 73, 104, 209, 12, 129, 113, 30, 153, 250, 82, 211, 45, 42, 194, 146, 117, 139, 148, 67, 150, 21, 19,
  161, 98, 120, 110, 166, 143, 27, 109, 236, 68, 31, 173, 126, 239, 141, 194, 237, 251, 90, 168, 132, 115, 139, 38,
  45, 205, 142, 121, 33, 197, 229, 132, 23, 246, 230, 13, 182, 158, 144, 164, 16, 72, 149, 123, 21, 16, 180, 240,
  211, 150, 243, 119, 225, 167, 32, 156, 14, 186, 23, 159, 6, 228, 102, 37, 118, 199, 5, 173, 162, 147, 80, 248,
  141, 107, 232, 112, 117, 16, 164, 16, 80, 214, 4, 200, 244, 200, 115, 181, 162, 112, 32, 177, 176, 120, 225, 246,
  140, 166, 207, 194, 237, 213, 209, 29, 75, 211, 154, 177, 21, 248, 61, 102, 61, 152, 94, 20, 142, 208, 173, 117,
  39, 28, 225, 41, 105, 120, 24, 111, 169, 210, 132, 174, 226, 160, 241, 252, 217, 85, 221, 46, 192, 140, 186, 17,
  32, 151, 10, 118, 159, 10, 112, 151, 204, 234, 94, 20, 245, 92, 69, 208, 150, 134, 47, 154, 80, 74, 205, 111,
  50, 161, 40, 45, 59, 163, 110, 238, 159, 53, 185, 221, 167, 210, 87, 119, 178, 118, 126, 70, 166, 74, 127, 136,
  198, 85, 227, 237, 198, 239, 216, 76, 106, 18, 242, 252, 162, 40, 252, 84, 133, 113, 86, 248, 169, 116, 21, 202,
  238, 24, 152, 89, 229, 214, 155, 168, 122, 237, 164, 130, 173, 235, 218, 211, 132, 63, 207, 2, 151, 201, 70, 107,
  90, 18, 222, 181, 192, 161, 18, 30, 240, 168, 44, 14, 146, 77, 55, 218, 139, 215, 227, 236, 231, 90, 243, 164,
  214, 143, 165, 149, 85, 172, 224, 247, 215, 156, 94, 221, 20, 193, 79, 237, 14, 79, 213, 254, 113, 212, 93, 15,
  113, 32, 172, 187, 222, 255, 196, 27, 245, 243, 102, 240, 65, 166, 197, 201, 238, 47, 84, 146, 125, 210, 134, 176,
  9, 66, 234, 193, 119, 19, 104, 231, 11, 175, 233, 126, 222, 12, 174, 210, 245, 158, 98, 103, 185, 251, 217, 125,
  29, 88, 215, 105, 158, 182, 183, 108, 134, 150, 198, 230, 54, 225, 207, 88, 111, 119, 186, 159, 177, 222, 182, 116,
  17, 9, 144, 124, 207, 34, 207, 16, 54, 23, 174, 31, 167, 67, 62, 140, 135, 143, 109, 162, 81, 216, 59, 1,
  167, 192, 174, 64, 209, 57, 14, 221, 207, 177, 14, 3, 187, 166, 250, 66, 108, 116, 195, 40, 154, 133, 237, 30,
  239, 203, 222, 174, 213, 245, 78, 96, 158, 215, 234, 125, 40, 132, 10, 209, 162, 120, 220, 15, 22, 185, 205, 69,
  252, 152, 46, 96, 11, 165, 41, 26, 122, 161, 91, 178, 168, 0, 151, 85, 199, 22, 89, 80, 185, 28, 62, 206,
  5, 88, 53, 188, 96, 146, 131, 101, 77, 152, 183, 8, 101, 133, 46, 239, 160, 175, 188, 221, 31, 81, 148, 67,
  186, 188, 249, 68, 55, 117, 77, 225, 221, 12, 171, 233, 114, 113, 127, 94, 219, 189, 102, 100, 117, 181, 59, 6,
  196, 252, 116, 183, 107, 245, 248, 146, 238, 83, 19, 138, 70, 91, 97, 239, 192, 91, 239, 186, 222, 129, 63, 88,
  90, 5, 138, 158, 231, 61, 10, 20, 93, 102, 121, 236, 100, 26, 155, 233, 103, 145, 221, 233, 154, 213, 212, 230,
  172, 163, 172, 41, 83, 241, 223, 89, 83, 99, 23, 66, 178, 213, 163, 211, 65, 101, 63, 51, 43, 24, 160, 233,
  126, 198, 37, 199, 216, 157, 220, 180, 192, 188, 59, 185, 233, 18, 78, 246, 243, 5, 42, 126, 164, 48, 111, 247,
  101, 254, 89, 222, 196, 192, 151, 171, 188, 89, 3, 31, 63, 127, 0, 236, 126, 85, 194, 180, 105, 132, 253, 76,
  216, 74, 91, 186, 250, 131, 25, 78, 72, 246, 135, 112, 99, 7, 155, 240, 103, 172, 243, 216, 219, 207, 179, 254,
  141, 152, 78, 45, 185, 239, 34, 217, 193, 160, 179, 223, 190, 4, 26, 147, 19, 174, 63, 12, 129, 143, 166, 252,
  217, 19, 159, 76, 248, 243, 27, 21, 157, 240, 231, 199, 3, 50, 221, 207, 237, 137, 186, 105, 186, 159, 131, 194,
  58, 116, 39, 83, 84, 6, 232, 198, 37, 70, 68, 155, 101, 191, 234, 116, 222, 168, 203, 59, 95, 68, 106, 150,
  119, 190, 154, 227, 172, 69, 212, 69, 27, 93, 135, 6, 94, 121, 187, 118, 251, 86, 97, 103, 237, 181, 189, 174,
  181, 41, 155, 42, 219, 203, 24, 254, 204, 178, 67, 165, 171, 217, 235, 237, 119, 87, 76, 241, 83, 143, 112, 73,
  46, 156, 1, 225, 167, 94, 116, 53, 104, 186, 235, 19, 16, 53, 132, 113, 100, 176, 52, 234, 194, 243, 31, 31,
  105, 140, 29, 64, 80, 194, 168, 251, 25, 23, 130, 229, 214, 59, 99, 80, 207, 227, 171, 2, 131, 229, 172, 38,
  11, 40, 46, 129, 83, 187, 9, 241, 35, 193, 140, 188, 43, 167, 233, 126, 102, 137, 96, 215, 93, 79, 143, 239,
  188, 187, 158, 30, 223, 153, 17, 194, 226, 198, 57, 154, 114, 52, 247, 194, 176, 229, 207, 88, 95, 207, 188, 240,
  96, 100, 124, 60, 233, 58, 117, 146, 175, 233, 174, 247, 63, 241, 145, 181, 80, 214, 73, 188, 202, 237, 211, 4,
  39, 206, 91, 37, 29, 116, 212, 91, 142, 8, 66, 104, 221, 104, 162, 75, 89, 179, 213, 163, 71, 7, 102, 113,
  196, 181, 101, 203, 78, 158, 92, 187, 92, 157, 220, 84, 154, 173, 121, 198, 31, 225, 185, 16, 2, 177, 130, 131,
  219, 32, 81, 146, 35, 52, 225, 245, 154, 222, 236, 186, 63, 220, 87, 59, 75, 153, 188, 201, 210, 98, 154, 30,
  95, 65, 106, 148, 173, 78, 211, 108, 57, 187, 158, 94, 143, 138, 213, 130, 7, 28, 85, 165, 22, 231, 91, 245,
  191, 181, 151, 109, 219, 160, 36, 186, 197, 131, 25, 117, 215, 251, 151, 219, 203, 90, 216, 60, 111, 96, 180, 32,
  202, 149, 15, 100, 193, 76, 19, 7, 231, 99, 80, 52, 120, 30, 83, 140, 66, 53, 69, 93, 83, 195, 4, 133,
  186, 205, 96, 0, 27, 132, 243, 54, 123, 153, 235, 82, 237, 86, 26, 146, 213, 74, 204, 73, 133, 166, 27, 173,
  169, 252, 127, 247, 51, 8, 101, 175, 46, 23, 29, 61, 188, 89, 194, 72, 229, 38, 140, 178, 159, 149, 79, 172,
  102, 163, 105, 115, 7, 203, 90, 48, 229, 148, 91, 253, 252, 30, 216, 164, 90, 24, 178, 237, 82, 21, 211, 3,
  12, 203, 154, 112, 106, 117, 68, 246, 225, 207, 165, 92, 248, 166, 233, 4, 142, 197, 160, 30, 53, 133, 153, 5,
  165, 179, 25, 189, 83, 147, 93, 15, 69, 14, 160, 218, 60, 160, 132, 179, 180, 0, 112, 220, 115, 161, 184, 177,
  160, 53, 201, 180, 99, 203, 246, 141, 178, 56, 226, 18, 177, 87, 215, 219, 234, 210, 140, 198, 189, 22, 49, 12,
  236, 205, 53, 151, 12, 39, 202, 108, 124, 21, 75, 147, 77, 220, 58, 163, 236, 103, 229, 17, 234, 209, 245, 252,
  94, 235, 159, 130, 121, 172, 182, 48, 193, 32, 23, 48, 36, 58, 54, 243, 98, 79, 4, 163, 149, 112, 166, 40,
  59, 57, 96, 193, 185, 118, 189, 41, 138, 59, 105, 92, 102, 90, 217, 67, 163, 47, 88, 67, 49, 124, 250, 53,
  24, 24, 117, 63, 39, 168, 1, 206, 122, 39, 192, 16, 159, 125, 181, 74, 163, 17, 249, 168, 107, 71, 57, 200,
  33, 131, 197, 37, 138, 111, 6, 241, 32, 53, 225, 245, 154, 230, 237, 194, 159, 113, 81, 136, 135, 63, 199, 120,
  201, 151, 62, 154, 44, 153, 140, 171, 71, 140, 7, 149, 38, 188, 30, 53, 133, 64, 216, 74, 142, 217, 145, 172,
  108, 224, 102, 68, 209, 216, 15, 240, 225, 139, 186, 235, 77, 109, 9, 116, 215, 39, 200, 66, 202, 250, 124, 225,
  183, 85, 77, 168, 244, 48, 60, 154, 80, 233, 170, 140, 81, 247, 115, 24, 4, 157, 236, 231, 48, 146, 59, 221,
  207, 45, 1, 175, 178, 232, 224, 42, 118, 45, 217, 186, 78, 62, 66, 41, 44, 158, 94, 84, 212, 93, 15, 133,
  194, 178, 251, 153, 103, 121, 124, 247, 81, 217, 121, 99, 235, 238, 68, 203, 37, 72, 193, 237, 247, 3, 36, 194,
  12, 105, 43, 7, 2, 38, 223, 108, 187, 163, 232, 126, 190, 243, 44, 208, 109, 134, 235, 45, 55, 43, 89, 108,
  123, 120, 23, 45, 198, 137, 67, 155, 238, 122, 79, 5, 78, 93, 28, 206, 220, 45, 179, 166, 220, 179, 186, 86,
  237, 122, 192, 46, 143, 54, 67, 192, 208, 225, 204, 171, 106, 250, 108, 36, 236, 147, 192, 91, 87, 121, 253, 58,
  160, 242, 180, 41, 209, 47, 111, 53, 221, 0, 41, 50, 62, 194, 228, 120, 170, 156, 135, 245, 11, 152, 111, 11,
  215, 95, 41, 108, 28, 198, 83, 254, 248, 96, 164, 236, 212, 211, 188, 71, 185, 25, 179, 7, 208, 114, 214, 229,
  184, 13, 35, 97, 83, 49, 44, 183, 194, 122, 5, 26, 183, 119, 63, 227, 234, 8, 168, 201, 174, 183, 53, 33,
  151, 253, 28, 54, 219, 32, 107, 202, 140, 228, 82, 21, 121, 129, 9, 183, 102, 222, 148, 14, 163, 37, 93, 4,
  20, 41, 86, 187, 99, 232, 255, 35, 132, 199, 188, 232, 92, 10, 63, 13, 74, 241, 27, 206, 125, 78, 120, 121,
  36, 204, 237, 160, 144, 104, 248, 51, 175, 118, 163, 240, 103, 92, 249, 13, 35, 229, 31, 27, 131, 161, 202, 63,
  206, 189, 202, 151, 77, 45, 40, 56, 39, 41, 51, 116, 87, 119, 87, 246, 201, 53, 139, 173, 204, 85, 224, 109,
  100, 216, 39, 87, 153, 29, 137, 48, 127, 62, 157, 118, 97, 61, 67, 249, 112, 71, 186, 124, 154, 74, 34, 118,
  173, 12, 93, 114, 238, 86, 24, 70, 84, 54, 18, 158, 252, 222, 1, 187, 27, 119, 117, 135, 87, 23, 114, 117,
  34, 255, 145, 240, 25, 155, 229, 221, 229, 245, 106, 35, 220, 186, 159, 195, 182, 152, 32, 117, 215, 215, 28, 184,
  203, 26, 243, 79, 96, 159, 77, 85, 252, 6, 33, 59, 102, 164, 142, 101, 246, 169, 244, 122, 139, 234, 83, 247,
  232, 162, 211, 220, 238, 197, 50, 152, 185, 191, 68, 24, 140, 132, 217, 45, 4, 229, 213, 102, 9, 90, 32, 176,
  196, 228, 60, 218, 146, 164, 202, 231, 143, 110, 245, 12, 114, 247, 165, 54, 222, 151, 198, 185, 78, 68, 48, 102,
  10, 179, 36, 172, 141, 180, 179, 10, 8, 27, 181, 107, 139, 39, 233, 242, 103, 159, 37, 99, 229, 47, 160, 4,
  145, 54, 114, 48, 54, 25, 41, 29, 121, 224, 220, 145, 44, 159, 220, 235, 153, 191, 181, 58, 156, 120, 97, 26,
  206, 180, 58, 146, 132, 113, 252, 111, 228, 204, 198, 77, 48, 255, 141, 228, 214, 83, 175, 143, 38, 203, 76, 28,
  205, 136, 112, 51, 167, 4, 7, 32, 147, 161, 246, 237, 68, 81, 43, 183, 100, 39, 164, 39, 24, 156, 150, 1,
  207, 10, 180, 13, 36, 130, 41, 213, 144, 56, 49, 181, 112, 206, 105, 11, 198, 205, 121, 231, 54, 70, 233, 102,
  17, 20, 146, 110, 150, 74, 248, 18, 221, 44, 6, 125, 105, 186, 60, 150, 190, 56, 116, 181, 158, 153, 181, 29,
  233, 6, 24, 234, 178, 211, 29, 84, 117, 32, 164, 139, 18, 203, 252, 185, 132, 151, 109, 230, 138, 229, 46, 38,
  49, 4, 50, 19, 89, 110, 54, 29, 1, 178, 152, 154, 154, 222, 101, 49, 53, 13, 35, 169, 233, 250, 29, 118,
  235, 166, 189, 56, 150, 101, 9, 40, 201, 212, 60, 28, 166, 16, 7, 148, 89, 10, 25, 147, 192, 248, 52, 217,
  49, 86, 109, 171, 178, 93, 205, 32, 176, 100, 159, 62, 30, 97, 174, 62, 157, 180, 42, 69, 210, 197, 214, 87,
  222, 201, 249, 120, 176, 166, 58, 76, 225, 22, 53, 47, 146, 134, 180, 224, 45, 36, 97, 167, 121, 254, 21, 177,
  63, 174, 200, 126, 64, 73, 36, 218, 95, 66, 130, 129, 92, 122, 108, 20, 230, 18, 147, 17, 36, 139, 40, 127,
  216, 170, 117, 122, 144, 70, 78, 226, 200, 152, 243, 86, 164, 145, 185, 119, 138, 88, 170, 98, 78, 88, 143, 248,
  204, 218, 216, 49, 193, 228, 249, 89, 74, 128, 17, 133, 145, 82, 148, 164, 203, 197, 125, 3, 191, 117, 16, 210,
  121, 246, 99, 30, 247, 16, 124, 172, 181, 228, 41, 170, 36, 162, 171, 30, 83, 239, 23, 99, 139, 106, 69, 151,
  8, 159, 33, 130, 96, 87, 246, 137, 58, 131, 149, 164, 204, 7, 16, 130, 186, 86, 125, 122, 210, 192, 163, 73,
  82, 253, 245, 40, 90, 253, 98, 209, 73, 186, 108, 1, 85, 13, 57, 119, 99, 192, 165, 66, 10, 54, 200, 216,
  198, 4, 227, 219, 144, 142, 166, 122, 38, 48, 182, 95, 244, 140, 169, 214, 177, 38, 237, 161, 14, 0, 0, 218,
  125, 27, 26, 108, 178, 62, 81, 225, 133, 107, 39, 31, 44, 181, 148, 154, 162, 221, 3, 236, 252, 79, 140, 59,
  172, 90, 138, 117, 252, 70, 183, 84, 80, 149, 240, 146, 236, 122, 230, 138, 223, 93, 83, 218, 136, 248, 187, 136,
  86, 148, 86, 102, 223, 36, 104, 245, 204, 46, 192, 231, 196, 92, 34, 253, 140, 203, 213, 208, 248, 25, 20, 184,
  128, 112, 228, 102, 39, 87, 101, 5, 135, 203, 184, 218, 255, 184, 192, 143, 108, 188, 147, 153, 15, 124, 88, 215,
  67, 140, 250, 16, 126, 52, 55, 8, 199, 2, 175, 124, 147, 223, 89, 106, 215, 3, 127, 23, 143, 0, 180, 228,
  155, 172, 79, 230, 40, 170, 80, 239, 74, 151, 86, 153, 209, 82, 227, 66, 67, 55, 51, 138, 84, 207, 138, 202,
  199, 94, 219, 77, 112, 70, 242, 188, 27, 138, 118, 129, 74, 73, 120, 189, 159, 57, 10, 241, 231, 71, 34, 45,
  93, 68, 98, 51, 252, 187, 97, 124, 69, 238, 116, 255, 243, 193, 198, 178, 201, 250, 28, 156, 51, 218, 245, 233,
  243, 49, 54, 236, 179, 16, 177, 99, 55, 218, 46, 192, 243, 174, 94, 129, 196, 78, 89, 83, 241, 38, 71, 111,
  178, 235, 107, 182, 30, 103, 227, 142, 76, 123, 206, 142, 89, 146, 161, 147, 125, 74, 255, 213, 34, 251, 84, 122,
  209, 121, 245, 41, 177, 33, 3, 233, 211, 193, 102, 33, 19, 225, 31, 101, 11, 70, 186, 209, 254, 16, 9, 117,
  63, 139, 199, 205, 42, 234, 194, 84, 218, 1, 154, 253, 81, 56, 108, 90, 250, 99, 241, 235, 177, 211, 194, 114,
  153, 151, 168, 41, 198, 69, 252, 54, 217, 31, 188, 0, 207, 171, 62, 185, 118, 90, 62, 125, 126, 21, 5, 115,
  250, 220, 106, 4, 55, 245, 41, 150, 36, 44, 251, 195, 195, 236, 25, 69, 216, 66, 2, 51, 196, 112, 0, 188,
  183, 171, 233, 9, 209, 73, 227, 202, 13, 150, 183, 237, 213, 100, 39, 51, 155, 136, 202, 78, 182, 180, 156, 155,
  93, 143, 23, 93, 64, 26, 183, 239, 224, 148, 210, 31, 1, 10, 77, 148, 236, 122, 129, 231, 91, 221, 201, 185,
  133, 187, 187, 159, 131, 38, 27, 117, 63, 199, 120, 68, 12, 243, 137, 225, 122, 215, 229, 55, 76, 146, 61, 75,
  189, 41, 144, 81, 150, 221, 157, 172, 229, 154, 238, 15, 247, 181, 225, 221, 31, 166, 84, 235, 187, 159, 221, 235,
  53, 132, 77, 1, 82, 169, 10, 127, 76, 52, 223, 62, 145, 77, 181, 35, 43, 60, 251, 148, 254, 236, 119, 182,
  168, 136, 92, 209, 154, 238, 143, 213, 150, 129, 90, 110, 103, 182, 156, 157, 16, 104, 163, 172, 254, 32, 116, 151,
  251, 37, 157, 135, 212, 166, 97, 83, 245, 9, 5, 97, 202, 57, 249, 0, 119, 62, 14, 24, 127, 58, 66, 220,
  212, 13, 150, 240, 200, 88, 86, 167, 123, 137, 177, 150, 184, 134, 145, 88, 215, 23, 160, 0, 113, 66, 96, 148,
  248, 54, 132, 112, 230, 149, 229, 38, 117, 78, 72, 30, 77, 217, 167, 166, 55, 214, 242, 143, 124, 165, 33, 97,
  62, 207, 229, 12, 148, 226, 18, 181, 102, 27, 117, 39, 251, 42, 125, 238, 158, 177, 165, 245, 146, 229, 118, 19,
  34, 127, 88, 115, 91, 4, 52, 171, 60, 168, 87, 90, 82, 121, 65, 141, 26, 36, 210, 201, 186, 23, 254, 132,
  16, 18, 148, 113, 163, 48, 45, 118, 240, 66, 61, 110, 155, 195, 52, 146, 165, 125, 73, 245, 56, 250, 131, 120,
  13, 190, 114, 115, 212, 44, 217, 154, 238, 15, 17, 14, 177, 226, 201, 131, 175, 57, 151, 22, 120, 225, 4, 242,
  220, 239, 194, 169, 130, 130, 25, 220, 235, 67, 146, 93, 159, 0, 2, 113, 57, 217, 221, 207, 55, 137, 54, 215,
  59, 77, 140, 100, 6, 73, 14, 52, 221, 245, 74, 162, 228, 187, 236, 188, 208, 123, 117, 169, 46, 23, 180, 235,
  46, 195, 165, 210, 75, 211, 245, 169, 93, 34, 181, 59, 153, 162, 171, 97, 22, 37, 94, 64, 193, 42, 202, 141,
  134, 95, 52, 221, 51, 68, 6, 40, 195, 63, 150, 169, 4, 118, 99, 243, 17, 81, 203, 98, 74, 6, 76, 39,
  209, 157, 220, 27, 60, 164, 75, 251, 117, 196, 55, 77, 119, 114, 216, 218, 88, 41, 183, 145, 196, 90, 168, 87,
  157, 186, 206, 41, 232, 24, 184, 8, 25, 133, 163, 5, 189, 173, 12, 227, 112, 106, 105, 31, 230, 18, 10, 237,
  35, 108, 62, 31, 29, 89, 183, 164, 77, 219, 209, 174, 10, 51, 236, 229, 53, 229, 31, 124, 108, 67, 194, 22,
  32, 137, 108, 61, 153, 32, 167, 168, 167, 41, 44, 62, 163, 143, 98, 227, 195, 168, 131, 36, 203, 16, 171, 25,
  27, 85, 240, 165, 149, 45, 38, 24, 228, 165, 76, 72, 48, 91, 248, 0, 107, 186, 63, 112, 9, 123, 121, 127,
  108, 116, 177, 69, 158, 15, 246, 26, 139, 90, 151, 52, 162, 140, 231, 192, 72, 46, 246, 200, 177, 122, 212, 92,
  12, 208, 230, 177, 244, 28, 24, 77, 65, 29, 59, 104, 178, 62, 129, 91, 136, 100, 39, 159, 25, 40, 115, 198,
  29, 252, 230, 180, 131, 127, 233, 245, 111, 36, 27, 119, 112, 193, 121, 118, 23, 82, 64, 230, 166, 108, 242, 132,
  126, 35, 85, 152, 39, 10, 2, 171, 62, 7, 19, 47, 71, 207, 240, 66, 185, 174, 233, 250, 132, 130, 94, 214,
  157, 172, 45, 159, 48, 251, 72, 64, 188, 188, 242, 196, 146, 140, 22, 152, 38, 129, 128, 119, 53, 97, 159, 218,
  1, 153, 195, 147, 5, 88, 90, 102, 127, 9, 159, 255, 123, 82, 48, 152, 40, 135, 116, 95, 122, 214, 221, 170,
  204, 67, 43, 144, 122, 24, 21, 179, 8, 140, 46, 42, 94, 165, 225, 217, 128, 2, 1, 85, 170, 90, 21, 153,
  121, 2, 212, 27, 236, 153, 43, 177, 242, 16, 62, 27, 162, 84, 238, 254, 205, 210, 8, 41, 176, 4, 175, 212,
  51, 31, 137, 223, 236, 203, 237, 208, 225, 54, 86, 30, 194, 193, 94, 158, 245, 223, 46, 224, 193, 12, 11, 23,
  229, 71, 254, 63, 59, 77, 184, 93, 16, 135, 217, 160, 187, 0, 33, 214, 89, 77, 24, 18, 32, 179, 190, 240,
  59, 113, 78, 124, 97, 84, 8, 202, 207, 194, 33, 98, 72, 10, 133, 65, 193, 144, 127, 184, 233, 242, 16, 46,
  216, 167, 13, 136, 220, 150, 84, 26, 240, 231, 155, 169, 52, 196, 86, 224, 3, 43, 168, 125, 111, 180, 93, 80,
  251, 64, 217, 186, 120, 24, 207, 178, 223, 132, 121, 8, 58, 190, 15, 43, 103, 22, 44, 31, 230, 241, 202, 67,
  162, 251, 18, 159, 20, 88, 87, 50, 171, 158, 172, 238, 130, 34, 198, 229, 221, 20, 4, 204, 226, 113, 202, 84,
  5, 29, 47, 123, 227, 47, 159, 109, 218, 46, 35, 5, 207, 5, 197, 163, 85, 232, 111, 91, 234, 251, 188, 95,
  23, 237, 208, 37, 227, 174, 14, 152, 176, 252, 93, 105, 228, 230, 225, 109, 186, 60, 132, 191, 241, 119, 223, 129,
  181, 95, 202, 190, 99, 54, 153, 220, 229, 241, 161, 8, 44, 91, 223, 3, 126, 83, 246, 56, 205, 195, 171, 138,
  236, 42, 76, 15, 25, 89, 197, 197, 45, 32, 195, 176, 80, 142, 243, 133, 97, 189, 32, 145, 8, 199, 89, 238,
  123, 112, 84, 14, 1, 168, 140, 185, 28, 144, 1, 68, 88, 24, 67, 240, 118, 220, 48, 42, 109, 116, 103, 229,
  250, 128, 76, 21, 202, 211, 81, 103, 56, 133, 185, 192, 192, 141, 26, 41, 243, 184, 68, 144, 92, 6, 5, 40,
  58, 164, 92, 33, 6, 41, 172, 81, 152, 199, 139, 26, 254, 240, 194, 177, 184, 120, 221, 131, 41, 242, 80, 187,
  86, 130, 70, 248, 119, 155, 147, 98, 142, 233, 78, 126, 225, 143, 99, 19, 230, 209, 221, 129, 48, 28, 229, 64,
  148, 74, 247, 93, 240, 227, 137, 174, 114, 177, 102, 171, 97, 30, 194, 129, 76, 194, 60, 2, 223, 18, 142, 132,
  121, 116, 39, 189, 10, 243, 0, 27, 129, 209, 229, 241, 7, 130, 111, 164, 204, 195, 67, 7, 118, 89, 54, 106,
  138, 213, 176, 108, 75, 154, 18, 69, 225, 40, 31, 232, 202, 187, 239, 192, 242, 159, 119, 149, 139, 173, 223, 239,
  242, 208, 240, 243, 221, 205, 2, 101, 182, 222, 166, 91, 127, 216, 68, 114, 87, 249, 72, 99, 187, 44, 12, 2,
  17, 81, 89, 251, 20, 123, 118, 186, 71, 99, 136, 227, 116, 3, 149, 178, 231, 53, 234, 130, 130, 119, 216, 213,
  133, 84, 117, 158, 191, 139, 138, 215, 237, 106, 21, 131, 128, 73, 47, 163, 196, 158, 15, 42, 59, 113, 196, 30,
  4, 140, 186, 60, 170, 202, 8, 119, 121, 32, 136, 20, 159, 166, 195, 39, 194, 14, 74, 215, 16, 102, 134, 198,
  185, 18, 119, 6, 18, 204, 87, 82, 120, 154, 178, 158, 15, 171, 120, 226, 69, 194, 229, 180, 178, 232, 21, 196,
  111, 77, 33, 16, 43, 179, 44, 10, 131, 194, 104, 198, 223, 5, 133, 209, 140, 191, 27, 246, 131, 163, 103, 54,
  108, 250, 30, 111, 231, 34, 19, 114, 184, 52, 97, 30, 22, 157, 230, 178, 202, 77, 56, 24, 254, 110, 4, 129,
  117, 128, 149, 111, 53, 82, 91, 19, 230, 241, 2, 215, 198, 251, 206, 189, 213, 149, 116, 158, 251, 151, 83, 30,
  4, 117, 243, 169, 190, 61, 12, 234, 72, 105, 186, 94, 132, 71, 243, 101, 61, 17, 123, 51, 145, 162, 13, 10,
  111, 51, 20, 245, 63, 199, 176, 166, 123, 255, 13, 20, 110, 55, 157, 187, 74, 62, 235, 249, 168, 237, 31, 71,
  11, 255, 52, 85, 145, 95, 174, 63, 245, 141, 132, 121, 240, 116, 66, 148, 202, 254, 249, 134, 65, 226, 17, 86,
  147, 100, 36, 12, 169, 106, 110, 110, 55, 96, 254, 91, 214, 234, 59, 178, 117, 77, 52, 97, 80, 187, 134, 104,
  203, 81, 244, 188, 173, 118, 101, 91, 70, 32, 12, 247, 161, 169, 18, 73, 19, 182, 148, 231, 24, 52, 204, 227,
  18, 3, 107, 216, 82, 92, 121, 197, 174, 149, 247, 147, 131, 52, 97, 30, 194, 17, 74, 203, 239, 218, 219, 11,
  60, 223, 125, 119, 42, 39, 189, 3, 34, 245, 92, 19, 166, 170, 41, 59, 44, 140, 202, 199, 194, 177, 246, 29,
  144, 65, 209, 166, 141, 180, 82, 169, 205, 92, 238, 31, 12, 140, 202, 245, 119, 193, 27, 117, 169, 106, 82, 177,
  200, 134, 165, 64, 178, 53, 172, 183, 21, 119, 158, 5, 36, 55, 5, 57, 137, 13, 214, 7, 54, 163, 46, 15,
  102, 19, 174, 93, 194, 6, 25, 100, 170, 216, 218, 74, 50, 49, 17, 166, 129, 207, 65, 250, 248, 64, 226, 78,
  244, 161, 117, 95, 136, 166, 219, 192, 3, 176, 65, 23, 68, 130, 193, 54, 171, 149, 4, 175, 33, 63, 135, 23,
  152, 5, 106, 186, 60, 198, 46, 132, 69, 119, 217, 120, 37, 245, 129, 118, 30, 197, 132, 241, 95, 118, 60, 144,
  164, 137, 220, 128, 0, 77, 23, 210, 159, 245, 243, 48, 164, 63, 101, 42, 93, 251, 41, 80, 6, 141, 206, 32,
  171, 108, 21, 133, 169, 254, 60, 254, 8, 163, 234, 23, 140, 23, 134, 33, 246, 24, 190, 187, 42, 244, 241, 89,
  53, 118, 225, 50, 6, 154, 46, 143, 157, 153, 84, 217, 69, 104, 162, 189, 179, 205, 133, 107, 51, 85, 39, 15,
  6, 197, 185, 10, 83, 181, 97, 31, 210, 229, 17, 95, 38, 185, 203, 35, 254, 244, 86, 54, 75, 75, 96, 216,
  108, 22, 129, 14, 49, 77, 108, 177, 226, 101, 96, 254, 213, 200, 27, 20, 149, 121, 104, 112, 8, 44, 103, 161,
  23, 127, 28, 198, 22, 183, 21, 64, 219, 221, 243, 60, 158, 83, 48, 109, 30, 222, 179, 236, 4, 15, 173, 47,
  85, 126, 28, 22, 232, 163, 169, 224, 41, 77, 74, 53, 139, 58, 198, 23, 90, 248, 140, 253, 236, 155, 92, 144,
  210, 3, 16, 205, 123, 91, 147, 81, 23, 49, 210, 8, 147, 174, 83, 212, 109, 0, 221, 188, 167, 177, 61, 179,
  199, 25, 138, 54, 86, 9, 173, 45, 48, 86, 18, 114, 56, 176, 69, 1, 28, 128, 62, 153, 235, 154, 160, 155,
  110, 108, 246, 13, 61, 118, 182, 174, 14, 233, 16, 74, 105, 97, 57, 138, 110, 43, 187, 78, 121, 118, 132, 100,
  63, 243, 233, 172, 183, 126, 6, 5, 118, 0, 180, 200, 32, 48, 8, 70, 174, 112, 43, 238, 200, 65, 209, 50,
  231, 35, 248, 94, 0, 249, 86, 240, 252, 167, 251, 246, 170, 113, 115, 191, 190, 53, 157, 22, 160, 56, 255, 57,
  45, 80, 229, 9, 66, 36, 194, 189, 134, 129, 252, 13, 124, 248, 0, 240, 167, 34, 4, 64, 213, 69, 111, 153,
  0, 133, 193, 7, 174, 0, 10, 187, 251, 11, 12, 79, 241, 18, 65, 237, 226, 145, 62, 123, 74, 211, 205, 219,
  40, 239, 172, 171, 212, 84, 142, 108, 119, 194, 208, 94, 203, 110, 125, 249, 216, 229, 52, 97, 30, 181, 114, 228,
  195, 19, 48, 22, 180, 135, 131, 209, 84, 92, 14, 59, 37, 48, 255, 77, 83, 214, 243, 161, 220, 179, 172, 103,
  40, 16, 118, 217, 33, 81, 162, 134, 48, 34, 158, 97, 115, 54, 97, 203, 41, 34, 22, 195, 157, 199, 102, 32,
  134, 59, 143, 20, 121, 238, 62, 165, 111, 108, 213, 125, 138, 69, 132, 179, 91, 82, 244, 132, 129, 81, 152, 221,
  107, 185, 140, 240, 181, 159, 1, 150, 221, 184, 179, 192, 222, 186, 159, 249, 36, 31, 103, 39, 7, 76, 198, 203,
  78, 14, 60, 0, 86, 212, 125, 137, 143, 245, 175, 43, 167, 230, 108, 102, 214, 169, 190, 130, 229, 236, 231, 38,
  85, 237, 89, 83, 49, 32, 184, 142, 178, 241, 220, 155, 45, 103, 51, 240, 25, 76, 207, 222, 115, 31, 173, 153,
  197, 209, 180, 119, 163, 138, 35, 110, 239, 70, 21, 71, 220, 72, 175, 168, 133, 63, 175, 124, 53, 93, 254, 226,
  157, 66, 186, 113, 71, 50, 190, 117, 227, 62, 18, 94, 238, 242, 159, 149, 132, 208, 157, 128, 81, 187, 197, 168,
  203, 99, 22, 235, 98, 22, 177, 251, 28, 179, 44, 187, 115, 8, 130, 213, 222, 49, 136, 4, 172, 113, 251, 241,
  221, 57, 141, 242, 188, 97, 166, 9, 91, 217, 117, 60, 24, 182, 178, 43, 217, 49, 108, 69, 126, 103, 125, 215,
  96, 110, 237, 13, 154, 48, 208, 85, 184, 110, 225, 84, 166, 114, 216, 186, 252, 103, 233, 121, 118, 63, 138, 22,
  60, 186, 233, 62, 11, 155, 147, 156, 53, 191, 185, 134, 51, 59, 166, 150, 204, 121, 214, 188, 153, 254, 161, 170,
  80, 17, 8, 59, 213, 167, 124, 120, 44, 171, 93, 5, 71, 32, 210, 148, 217, 65, 121, 48, 46, 167, 42, 203,
  124, 92, 110, 174, 249, 16, 207, 138, 169, 155, 102, 190, 81, 151, 93, 245, 173, 13, 239, 250, 167, 93, 104, 206,
  245, 244, 202, 204, 89, 47, 22, 220, 157, 19, 73, 56, 96, 0, 69, 130, 25, 105, 86, 70, 147, 5, 138, 176,
  21, 49, 219, 219, 193, 109, 72, 54, 238, 100, 157, 32, 35, 228, 158, 250, 165, 69, 93, 160, 60, 21, 13, 187,
  169, 98, 220, 86, 118, 155, 199, 252, 229, 179, 242, 151, 63, 136, 129, 131, 206, 64, 209, 178, 168, 12, 212, 159,
  205, 79, 248, 226, 174, 173, 229, 110, 97, 212, 102, 112, 71, 89, 162, 102, 227, 96, 229, 91, 169, 30, 215, 164,
  23, 9, 242, 149, 47, 47, 58, 231, 36, 31, 134, 111, 134, 175, 75, 203, 30, 56, 99, 143, 244, 241, 251, 146,
  108, 154, 174, 149, 4, 131, 136, 93, 43, 244, 94, 13, 179, 226, 28, 14, 44, 87, 43, 252, 157, 14, 49, 202,
  54, 231, 80, 170, 149, 141, 107, 208, 24, 222, 58, 57, 150, 252, 185, 18, 130, 168, 86, 216, 223, 148, 210, 189,
  208, 200, 173, 95, 87, 99, 139, 210, 31, 69, 67, 0, 132, 211, 13, 45, 96, 159, 62, 242, 239, 194, 191, 178,
  168, 237, 102, 137, 101, 115, 139, 71, 163, 81, 120, 194, 216, 227, 250, 112, 133, 141, 17, 77, 225, 188, 226, 113,
  141, 194, 89, 134, 202, 120, 118, 169, 242, 41, 61, 207, 106, 61, 163, 172, 66, 211, 101, 183, 78, 180, 60, 75,
  93, 115, 21, 123, 182, 208, 145, 228, 242, 42, 74, 116, 109, 124, 52, 221, 240, 185, 33, 132, 178, 193, 144, 82,
  193, 103, 113, 232, 78, 78, 215, 70, 19, 65, 165, 82, 19, 230, 225, 225, 5, 47, 204, 163, 24, 46, 231, 84,
  246, 99, 202, 99, 220, 188, 159, 42, 176, 183, 188, 115, 58, 217, 70, 186, 43, 182, 187, 87, 103, 97, 33, 119,
  20, 205, 98, 55, 227, 123, 111, 212, 5, 186, 138, 5, 63, 203, 103, 163, 107, 152, 53, 110, 211, 151, 213, 99,
  245, 152, 60, 172, 172, 181, 154, 59, 224, 65, 154, 106, 81, 103, 213, 116, 23, 185, 167, 235, 222, 158, 160, 57,
  31, 130, 20, 188, 78, 71, 136, 8, 102, 139, 154, 59, 17, 140, 86, 66, 171, 137, 44, 23, 81, 61, 32, 79,
  28, 45, 169, 153, 88, 254, 196, 167, 191, 27, 133, 173, 184, 132, 24, 10, 95, 35, 57, 238, 229, 229, 118, 147,
  115, 130, 87, 93, 94, 231, 14, 202, 63, 31, 181, 33, 148, 38, 62, 67, 110, 52, 233, 69, 139, 88, 78, 203,
  139, 108, 1, 21, 132, 245, 148, 112, 186, 178, 222, 242, 72, 49, 97, 213, 125, 134, 113, 58, 167, 203, 143, 3,
  157, 74, 54, 21, 207, 40, 231, 108, 231, 177, 97, 31, 85, 217, 162, 51, 244, 140, 123, 7, 171, 202, 21, 117,
  217, 189, 166, 131, 238, 166, 226, 57, 240, 150, 197, 17, 131, 225, 185, 58, 57, 44, 149, 64, 244, 140, 213, 101,
  196, 171, 238, 4, 140, 211, 81, 93, 118, 53, 91, 113, 186, 92, 64, 133, 153, 119, 135, 18, 205, 82, 237, 114,
  115, 204, 90, 94, 125, 4, 115, 129, 245, 199, 164, 99, 137, 161, 81, 88, 15, 234, 82, 132, 48, 245, 166, 42,
  94, 225, 19, 125, 45, 39, 178, 20, 84, 100, 152, 32, 5, 243, 31, 244, 68, 130, 33, 143, 246, 91, 179, 245,
  27, 87, 247, 128, 214, 104, 213, 246, 23, 73, 33, 80, 75, 123, 36, 152, 3, 182, 199, 200, 88, 6, 29, 64,
  38, 186, 236, 40, 255, 92, 74, 177, 105, 139, 104, 252, 65, 216, 249, 154, 77, 19, 102, 247, 26, 39, 187, 219,
  153, 158, 141, 157, 20, 37, 207, 86, 43, 156, 181, 7, 213, 93, 18, 85, 175, 158, 192, 69, 141, 160, 66, 128,
  182, 24, 117, 235, 119, 7, 222, 169, 54, 184, 244, 140, 160, 244, 130, 96, 128, 159, 149, 182, 217, 91, 23, 103,
  118, 238, 117, 77, 140, 205, 218, 224, 120, 19, 97, 84, 204, 144, 191, 187, 1, 199, 186, 48, 117, 181, 94, 62,
  116, 34, 233, 130, 122, 58, 116, 149, 5, 5, 79, 158, 53, 171, 199, 181, 41, 66, 85, 253, 48, 162, 107, 146,
  240, 46, 173, 203, 54, 221, 10, 36, 5, 132, 189, 131, 196, 169, 112, 118, 133, 121, 2, 29, 36, 233, 206, 110,
  59, 33, 159, 165, 186, 154, 240, 37, 155, 88, 173, 33, 127, 54, 182, 103, 58, 113, 9, 41, 202, 150, 192, 118,
  36, 8, 77, 97, 182, 71, 186, 49, 232, 19, 173, 118, 97, 241, 100, 233, 237, 22, 221, 101, 97, 84, 147, 5,
  225, 97, 86, 213, 137, 173, 233, 188, 51, 175, 94, 55, 167, 34, 146, 166, 145, 97, 232, 36, 86, 87, 16, 134,
  106, 194, 89, 110, 80, 141, 126, 181, 231, 145, 186, 217, 158, 53, 11, 142, 14, 221, 154, 230, 148, 13, 9, 166,
  18, 73, 60, 77, 56, 203, 186, 33, 173, 112, 186, 15, 7, 198, 210, 66, 126, 132, 37, 72, 75, 252, 191, 234,
  147, 132, 179, 36, 80, 185, 202, 102, 97, 12, 44, 96, 204, 115, 70, 229, 27, 165, 48, 198, 3, 94, 81, 212,
  138, 116, 9, 163, 38, 202, 101, 3, 163, 201, 91, 24, 15, 184, 119, 183, 54, 171, 113, 3, 196, 197, 93, 120,
  186, 185, 214, 248, 160, 213, 228, 228, 241, 167, 212, 119, 22, 124, 225, 49, 45, 102, 120, 225, 231, 85, 210, 112,
  187, 146, 231, 221, 225, 192, 19, 221, 187, 228, 81, 199, 231, 221, 88, 253, 112, 24, 56, 126, 18, 30, 230, 100,
  121, 212, 131, 49, 19, 15, 9, 190, 134, 41, 195, 148, 163, 162, 130, 170, 172, 239, 83, 5, 7, 89, 112, 89,
  16, 156, 108, 186, 234, 151, 221, 122, 102, 107, 88, 20, 150, 183, 242, 0, 132, 175, 110, 173, 191, 192, 149, 52,
  11, 190, 178, 10, 69, 23, 124, 210, 129, 18, 155, 44, 97, 79, 138, 203, 82, 217, 55, 114, 57, 157, 178, 5,
  149, 130, 41, 67, 228, 126, 38, 149, 226, 41, 125, 108, 219, 13, 193, 245, 200, 137, 162, 203, 211, 12, 238, 86,
  215, 240, 234, 136, 131, 238, 113, 255, 104, 178, 221, 227, 154, 136, 80, 75, 178, 122, 14, 204, 38, 103, 121, 232,
  176, 177, 15, 83, 181, 53, 123, 23, 222, 23, 81, 145, 182, 27, 6, 151, 67, 153, 77, 86, 125, 220, 2, 88,
  234, 162, 190, 190, 140, 72, 43, 26, 254, 190, 152, 25, 2, 176, 179, 67, 77, 177, 103, 189, 223, 110, 134, 27,
  29, 111, 211, 245, 147, 54, 25, 175, 91, 96, 23, 45, 98, 183, 64, 153, 136, 183, 110, 140, 28, 56, 9, 225,
  24, 104, 38, 20, 195, 237, 243, 249, 38, 223, 116, 173, 228, 233, 77, 214, 242, 104, 97, 194, 169, 5, 97, 73,
  133, 223, 154, 183, 108, 64, 72, 213, 148, 45, 139, 196, 172, 222, 21, 91, 225, 89, 28, 5, 33, 180, 104, 186,
  86, 118, 173, 198, 119, 81, 250, 47, 193, 235, 90, 193, 234, 116, 217, 229, 195, 146, 21, 201, 166, 235, 7, 53,
  33, 108, 182, 70, 10, 191, 123, 105, 13, 212, 13, 84, 82, 244, 162, 161, 230, 171, 113, 113, 57, 84, 103, 39,
  175, 71, 168, 198, 202, 234, 25, 124, 219, 62, 173, 113, 128, 2, 192, 41, 123, 50, 233, 209, 140, 7, 3, 155,
  57, 12, 98, 102, 125, 66, 136, 159, 39, 163, 157, 32, 128, 91, 189, 178, 101, 65, 97, 60, 116, 30, 41, 163,
  159, 197, 10, 93, 214, 115, 70, 57, 36, 172, 231, 77, 20, 226, 72, 24, 1, 148, 57, 159, 240, 70, 237, 121,
  124, 93, 235, 213, 181, 237, 72, 178, 60, 6, 151, 209, 102, 121, 164, 204, 133, 233, 54, 192, 85, 191, 28, 6,
  1, 22, 251, 220, 166, 139, 62, 55, 117, 110, 87, 207, 224, 28, 196, 108, 141, 89, 17, 178, 217, 26, 35, 211,
  240, 179, 204, 37, 230, 24, 102, 69, 155, 73, 126, 38, 233, 66, 17, 120, 219, 110, 173, 241, 248, 225, 224, 9,
  44, 106, 167, 12, 13, 194, 46, 135, 170, 154, 46, 117, 129, 173, 42, 91, 200, 21, 209, 236, 120, 16, 46, 176,
  222, 209, 56, 183, 24, 201, 69, 130, 97, 30, 81, 70, 147, 69, 135, 84, 210, 214, 218, 220, 157, 183, 161, 18,
  130, 169, 120, 153, 27, 244, 194, 232, 169, 52, 93, 108, 113, 233, 168, 186, 216, 226, 250, 166, 90, 23, 77, 26,
  202, 117, 66, 232, 94, 37, 94, 19, 214, 51, 107, 194, 43, 204, 67, 32, 97, 170, 179, 161, 18, 149, 56, 218,
  218, 187, 243, 40, 40, 90, 203, 101, 80, 106, 186, 186, 108, 141, 138, 100, 213, 47, 27, 152, 115, 162, 36, 47,
  195, 191, 227, 190, 185, 44, 16, 104, 19, 20, 145, 11, 77, 23, 37, 106, 234, 132, 44, 97, 198, 184, 162, 71,
  107, 30, 94, 77, 120, 9, 206, 227, 239, 215, 132, 173, 112, 4, 183, 11, 15, 50, 197, 34, 37, 133, 95, 178,
  97, 141, 120, 86, 95, 164, 62, 113, 235, 97, 86, 163, 154, 46, 74, 212, 20, 24, 213, 26, 60, 21, 17, 126,
  177, 121, 34, 128, 162, 248, 45, 194, 151, 229, 253, 148, 162, 137, 81, 212, 237, 134, 207, 204, 160, 27, 150, 50,
  186, 127, 55, 44, 32, 8, 172, 44, 225, 171, 189, 97, 85, 217, 163, 135, 106, 104, 194, 40, 233, 82, 155, 132,
  245, 240, 170, 56, 239, 214, 64, 106, 154, 213, 245, 131, 180, 181, 156, 166, 219, 168, 250, 64, 72, 183, 17, 63,
  236, 227, 238, 35, 164, 67, 103, 221, 216, 73, 129, 39, 72, 194, 232, 115, 19, 138, 134, 245, 136, 184, 241, 8,
  99, 130, 232, 208, 16, 142, 189, 234, 198, 163, 166, 107, 37, 104, 175, 131, 182, 6, 240, 7, 152, 37, 119, 180,
  15, 231, 164, 216, 228, 149, 1, 72, 89, 138, 211, 112, 94, 101, 121, 140, 59, 9, 232, 210, 52, 99, 142, 152,
  29, 198, 213, 87, 184, 90, 148, 76, 194, 104, 180, 40, 249, 33, 89, 103, 160, 7, 107, 32, 202, 220, 122, 35,
  194, 106, 186, 86, 120, 65, 57, 104, 151, 88, 226, 83, 121, 214, 147, 138, 139, 9, 211, 84, 61, 248, 15, 165,
  105, 150, 60, 71, 77, 119, 209, 151, 176, 151, 237, 137, 102, 184, 25, 204, 173, 137, 236, 80, 144, 96, 108, 231,
  156, 17, 99, 93, 74, 154, 39, 121, 106, 39, 249, 171, 5, 68, 153, 13, 224, 11, 85, 200, 215, 138, 11, 165,
  17, 188, 207, 174, 154, 174, 117, 40, 17, 78, 89, 43, 162, 180, 69, 141, 216, 186, 184, 135, 129, 252, 230, 113,
  183, 226, 248, 182, 33, 25, 64, 211, 77, 75, 243, 54, 185, 171, 103, 48, 131, 167, 181, 134, 154, 49, 79, 167,
  201, 24, 179, 131, 52, 89, 61, 248, 230, 77, 178, 60, 4, 26, 215, 103, 137, 51, 87, 89, 138, 202, 38, 175,
  28, 72, 211, 213, 238, 154, 34, 167, 139, 254, 143, 114, 83, 150, 61, 194, 121, 128, 234, 228, 2, 17, 166, 35,
  81, 200, 192, 179, 235, 133, 39, 108, 198, 10, 176, 252, 159, 73, 68, 164, 233, 162, 255, 195, 239, 217, 133, 140,
  58, 223, 126, 219, 93, 75, 214, 14, 145, 2, 234, 142, 114, 154, 164, 184, 67, 55, 38, 194, 60, 50, 195, 128,
  109, 38, 107, 143, 55, 0, 34, 14, 142, 152, 160, 80, 26, 238, 229, 0, 96, 36, 207, 142, 1, 214, 233, 249,
  76, 7, 66, 247, 229, 118, 65, 87, 19, 32, 185, 0, 129, 75, 32, 139, 49, 253, 91, 48, 166, 50, 194, 207,
  31, 163, 217, 108, 203, 205, 86, 175, 22, 189, 212, 117, 136, 183, 142, 191, 100, 236, 183, 153, 211, 37, 180, 2,
  104, 32, 115, 102, 253, 58, 30, 76, 88, 240, 129, 186, 41, 202, 224, 19, 60, 132, 149, 120, 193, 211, 62, 62,
  127, 214, 135, 119, 156, 133, 11, 129, 102, 112, 117, 27, 48, 166, 114, 86, 89, 99, 47, 162, 17, 146, 114, 128,
  90, 57, 90, 101, 187, 221, 6, 230, 202, 146, 63, 181, 243, 150, 83, 16, 19, 7, 53, 225, 254, 79, 0, 62,
  130, 4, 239, 29, 210, 149, 150, 2, 22, 61, 236, 182, 20, 99, 217, 255, 115, 145, 160, 165, 158, 229, 255, 158,
  32, 0, 40, 156, 136, 226, 15, 90, 220, 16, 245, 138, 6, 112, 90, 13, 29, 197, 91, 69, 244, 166, 16, 246,
  66, 90, 193, 77, 213, 159, 116, 24, 75, 96, 48, 235, 176, 113, 153, 59, 221, 162, 33, 113, 26, 187, 129, 242,
  172, 201, 119, 139, 218, 27, 2, 235, 22, 21, 193, 48, 152, 66, 244, 107, 251, 224, 139, 70, 174, 116, 28, 46,
  207, 226, 8, 199, 121, 166, 41, 41, 152, 43, 223, 207, 181, 4, 87, 187, 166, 158, 67, 24, 118, 77, 241, 180,
  220, 202, 126, 174, 165, 114, 158, 253, 44, 30, 87, 84, 162, 235, 183, 107, 175, 86, 215, 84, 213, 100, 153, 148,
  33, 55, 128, 246, 5, 28, 218, 254, 131, 49, 55, 63, 204, 12, 140, 56, 125, 46, 157, 134, 204, 38, 76, 112,
  139, 218, 61, 131, 108, 22, 172, 123, 230, 210, 42, 88, 214, 167, 216, 254, 171, 172, 207, 176, 16, 223, 38, 214,
  233, 60, 43, 143, 148, 100, 76, 153, 223, 43, 131, 163, 29, 40, 179, 34, 230, 0, 12, 215, 5, 53, 12, 219,
  48, 204, 227, 77, 132, 101, 133, 20, 141, 234, 249, 57, 103, 192, 176, 63, 169, 78, 12, 90, 3, 182, 178, 1,
  195, 30, 55, 133, 33, 1, 10, 78, 165, 232, 162, 63, 19, 241, 209, 69, 143, 26, 176, 186, 139, 30, 117, 167,
  97, 23, 61, 234, 206, 124, 138, 114, 133, 190, 19, 66, 101, 165, 135, 108, 171, 202, 74, 15, 85, 121, 137, 219,
  48, 19, 48, 166, 8, 23, 48, 243, 166, 18, 206, 109, 36, 98, 46, 156, 27, 77, 135, 104, 55, 55, 154, 27,
  85, 9, 45, 202, 159, 74, 141, 66, 113, 104, 31, 206, 73, 156, 32, 173, 114, 121, 226, 32, 212, 198, 223, 166,
  77, 5, 212, 75, 205, 172, 34, 66, 72, 93, 194, 186, 196, 70, 199, 146, 47, 166, 26, 77, 246, 145, 44, 59,
  207, 25, 134, 210, 44, 11, 34, 66, 104, 40, 163, 226, 103, 147, 28, 29, 138, 10, 134, 102, 1, 41, 12, 116,
  130, 210, 0, 219, 125, 156, 164, 97, 115, 133, 138, 68, 56, 157, 239, 42, 213, 172, 22, 231, 173, 101, 19, 81,
  66, 54, 128, 70, 140, 82, 225, 210, 108, 10, 217, 244, 108, 41, 159, 176, 130, 196, 58, 123, 190, 220, 93, 206,
  9, 5, 185, 245, 18, 69, 250, 4, 242, 17, 228, 87, 105, 142, 83, 146, 48, 11, 44, 89, 209, 57, 165, 37,
  178, 160, 104, 23, 169, 100, 163, 4, 196, 176, 151, 176, 170, 47, 220, 59, 81, 245, 19, 74, 50, 72, 162, 219,
  136, 249, 68, 121, 183, 176, 239, 161, 212, 137, 44, 4, 218, 3, 190, 89, 76, 15, 118, 153, 171, 152, 30, 96,
  40, 77, 76, 47, 216, 64, 38, 101, 181, 182, 1, 131, 15, 83, 106, 67, 120, 108, 34, 59, 232, 69, 227, 114,
  245, 96, 41, 240, 221, 236, 65, 230, 146, 171, 19, 78, 182, 20, 84, 184, 121, 107, 165, 150, 66, 177, 52, 213,
  90, 217, 36, 217, 178, 237, 56, 153, 140, 252, 34, 32, 177, 141, 8, 6, 141, 121, 0, 16, 140, 25, 153, 176,
  137, 174, 95, 50, 85, 158, 196, 70, 79, 119, 196, 113, 47, 224, 190, 40, 78, 72, 177, 53, 123, 201, 70, 229,
  233, 246, 122, 204, 17, 165, 173, 180, 74, 66, 58, 136, 39, 17, 147, 208, 228, 230, 200, 231, 145, 44, 143, 62,
  3, 26, 217, 119, 189, 136, 76, 163, 12, 224, 65, 3, 212, 100, 215, 151, 58, 205, 206, 174, 247, 163, 178, 92,
  77, 104, 170, 235, 172, 153, 208, 111, 140, 149, 51, 161, 123, 183, 144, 137, 42, 54, 64, 165, 223, 78, 116, 66,
  87, 229, 105, 162, 68, 160, 255, 141, 88, 187, 175, 179, 213, 68, 82, 48, 200, 184, 7, 20, 108, 240, 113, 169,
  40, 251, 116, 87, 152, 64, 245, 169, 136, 44, 91, 105, 201, 63, 131, 241, 198, 146, 253, 239, 150, 1, 38, 158,
  210, 189, 217, 88, 3, 13, 28, 164, 72, 38, 122, 139, 142, 184, 251, 144, 202, 141, 117, 135, 214, 21, 233, 145,
  146, 25, 192, 205, 255, 42, 168, 251, 130, 149, 55, 214, 64, 118, 122, 207, 140, 37, 57, 244, 179, 146, 130, 98,
  246, 119, 0, 53, 86, 167, 120, 8, 85, 141, 11, 237, 191, 155, 0, 184, 60, 81, 119, 193, 36, 237, 223, 35,
  105, 160, 224, 212, 223, 203, 64, 28, 136, 221, 64, 195, 154, 244, 215, 65, 122, 212, 160, 98, 161, 68, 95, 143,
  217, 143, 75, 193, 122, 65, 58, 155, 130, 24, 122, 67, 137, 180, 168, 138, 94, 72, 41, 75, 228, 209, 160, 214,
  99, 200, 233, 122, 179, 158, 61, 76, 224, 118, 61, 87, 13, 3, 176, 169, 38, 22, 168, 241, 144, 141, 81, 102,
  200, 179, 171, 98, 104, 99, 124, 247, 241, 184, 214, 240, 174, 132, 117, 194, 216, 89, 192, 228, 4, 13, 111, 186,
  120, 99, 60, 240, 134, 15, 170, 123, 219, 45, 195, 178, 25, 223, 17, 54, 92, 220, 124, 32, 124, 28, 226, 161,
  104, 88, 218, 126, 216, 248, 174, 111, 248, 236, 199, 54, 217, 131, 218, 232, 118, 178, 17, 66, 2, 215, 135, 159,
  166, 180, 85, 9, 11, 197, 213, 122, 20, 126, 179, 89, 11, 59, 28, 70, 81, 142, 93, 142, 54, 206, 2, 88,
  67, 103, 32, 230, 109, 105, 199, 56, 104, 229, 218, 133, 113, 154, 216, 130, 75, 227, 240, 194, 238, 200, 198, 17,
  117, 30, 223, 197, 46, 26, 23, 62, 27, 161, 155, 220, 64, 54, 194, 207, 50, 83, 147, 110, 140, 50, 17, 101,
  93, 21, 12, 226, 229, 187, 169, 226, 113, 58, 133, 113, 56, 136, 64, 234, 126, 62, 183, 186, 147, 197, 241, 252,
  87, 158, 36, 155, 59, 21, 144, 70, 54, 119, 42, 160, 183, 236, 152, 193, 64, 26, 221, 49, 6, 203, 229, 110,
  186, 42, 204, 136, 140, 116, 83, 117, 136, 48, 205, 226, 120, 79, 215, 148, 197, 241, 28, 215, 40, 59, 57, 240,
  106, 125, 213, 39, 148, 242, 170, 232, 228, 190, 186, 234, 37, 214, 167, 131, 25, 190, 165, 185, 115, 147, 168, 74,
  99, 140, 196, 134, 175, 78, 28, 135, 205, 154, 125, 41, 162, 151, 209, 166, 138, 55, 70, 225, 114, 245, 59, 4,
  92, 193, 44, 172, 193, 164, 106, 89, 230, 227, 122, 159, 179, 43, 198, 38, 87, 101, 69, 140, 13, 67, 176, 169,
  134, 123, 218, 42, 80, 141, 225, 9, 152, 33, 155, 219, 19, 93, 73, 23, 41, 221, 220, 203, 46, 82, 171, 226,
  185, 221, 141, 99, 205, 241, 108, 178, 79, 219, 190, 244, 101, 237, 68, 1, 181, 179, 62, 3, 5, 188, 24, 189,
  88, 235, 182, 113, 153, 183, 6, 202, 223, 80, 105, 47, 230, 124, 138, 110, 251, 126, 173, 7, 221, 220, 47, 232,
  76, 178, 79, 131, 2, 27, 100, 199, 136, 141, 40, 51, 138, 74, 10, 27, 161, 215, 148, 244, 10, 29, 95, 56,
  72, 132, 218, 14, 12, 221, 99, 53, 123, 202, 32, 233, 175, 127, 0, 118, 246, 86, 199, 107, 178, 146, 74, 57,
  177, 30, 203, 66, 212, 249, 27, 165, 35, 166, 98, 130, 227, 28, 215, 230, 5, 89, 101, 193, 195, 93, 81, 245,
  41, 47, 116, 167, 42, 82, 205, 18, 227, 81, 200, 91, 126, 198, 149, 144, 167, 73, 214, 253, 32, 156, 41, 123,
  161, 233, 202, 161, 15, 46, 144, 197, 198, 172, 215, 82, 138, 114, 63, 60, 254, 14, 130, 205, 215, 179, 26, 109,
  12, 252, 241, 7, 68, 90, 51, 116, 244, 81, 78, 226, 14, 110, 113, 216, 144, 90, 230, 199, 104, 32, 38, 121,
  71, 98, 205, 237, 58, 45, 193, 184, 4, 196, 43, 47, 10, 66, 223, 215, 93, 216, 207, 82, 185, 135, 52, 221,
  64, 58, 40, 194, 172, 146, 30, 71, 0, 33, 31, 63, 78, 75, 230, 109, 198, 197, 208, 94, 211, 149, 52, 18,
  109, 85, 90, 246, 23, 15, 187, 241, 188, 243, 214, 57, 90, 234, 21, 69, 97, 196, 173, 254, 55, 171, 71, 186,
  185, 95, 40, 135, 40, 145, 150, 116, 127, 230, 72, 74, 16, 80, 88, 211, 85, 161, 16, 216, 178, 43, 72, 188,
  54, 105, 53, 172, 0, 249, 187, 102, 13, 216, 240, 173, 81, 217, 176, 193, 39, 106, 178, 237, 141, 3, 127, 87,
  97, 249, 150, 56, 168, 186, 26, 171, 201, 84, 85, 239, 99, 240, 62, 186, 196, 193, 160, 22, 73, 181, 171, 221,
  136, 230, 104, 87, 43, 220, 182, 81, 45, 63, 251, 155, 154, 90, 126, 58, 124, 145, 92, 7, 90, 65, 83, 161,
  193, 18, 21, 166, 142, 185, 16, 115, 212, 156, 213, 84, 68, 89, 31, 73, 23, 105, 20, 160, 216, 236, 193, 24,
  111, 65, 209, 131, 238, 179, 218, 171, 7, 115, 75, 150, 219, 116, 75, 14, 254, 229, 159, 166, 118, 253, 250, 141,
  220, 90, 89, 50, 130, 54, 213, 75, 250, 5, 138, 243, 200, 78, 67, 82, 185, 100, 157, 94, 53, 223, 146, 138,
  88, 69, 161, 103, 181, 140, 203, 67, 193, 98, 153, 189, 99, 130, 25, 90, 21, 134, 172, 114, 225, 48, 107, 36,
  155, 123, 36, 174, 173, 20, 228, 88, 254, 114, 90, 33, 111, 162, 252, 36, 90, 108, 62, 6, 65, 127, 14, 131,
  24, 219, 130, 84, 137, 178, 109, 98, 153, 230, 96, 195, 78, 19, 174, 54, 210, 193, 36, 155, 43, 108, 129, 65,
  84, 156, 39, 213, 29, 165, 201, 160, 216, 234, 52, 213, 24, 162, 37, 88, 170, 7, 225, 197, 67, 70, 99, 63,
  61, 128, 78, 50, 112, 62, 95, 70, 147, 45, 233, 26, 240, 56, 59, 70, 122, 6, 127, 21, 193, 148, 40, 251,
  106, 194, 213, 216, 162, 36, 217, 174, 131, 227, 151, 163, 83, 162, 23, 190, 31, 119, 191, 217, 120, 65, 165, 183,
  193, 131, 73, 19, 70, 218, 127, 73, 34, 27, 100, 151, 59, 169, 149, 130, 220, 87, 21, 164, 96, 154, 19, 124,
  35, 172, 188, 194, 5, 241, 57, 255, 235, 205, 59, 1, 254, 3, 46, 202, 42, 49, 130, 43, 188, 153, 17, 166,
  218, 10, 248, 188, 91, 95, 160, 19, 109, 183, 126, 144, 142, 247, 46, 249, 155, 153, 159, 37, 64, 182, 80, 132,
  143, 194, 205, 10, 163, 35, 117, 237, 242, 84, 252, 232, 250, 158, 4, 213, 209, 245, 125, 42, 178, 97, 130, 39,
  104, 209, 179, 79, 153, 71, 252, 186, 235, 114, 253, 160, 192, 240, 19, 8, 201, 65, 101, 238, 173, 123, 153, 23,
  148, 117, 49, 20, 80, 132, 159, 208, 90, 105, 245, 118, 87, 222, 103, 157, 234, 32, 12, 30, 239, 16, 175, 137,
  15, 92, 141, 78, 183, 174, 47, 92, 8, 162, 221, 20, 34, 6, 122, 186, 89, 135, 174, 54, 117, 117, 224, 170,
  225, 239, 254, 231, 131, 32, 83, 34, 84, 234, 49, 226, 200, 140, 92, 4, 69, 78, 57, 67, 203, 86, 161, 112,
  80, 158, 14, 188, 225, 160, 60, 27, 26, 42, 0, 35, 234, 88, 47, 47, 133, 247, 235, 135, 11, 71, 128, 151,
  115, 23, 142, 32, 250, 164, 49, 28, 193, 14, 168, 181, 9, 69, 213, 169, 232, 183, 42, 23, 6, 204, 14, 97,
  167, 29, 136, 224, 186, 166, 48, 26, 239, 117, 63, 199, 196, 26, 237, 70, 19, 221, 168, 33, 1, 115, 168, 117,
  154, 189, 203, 46, 8, 218, 7, 5, 37, 64, 107, 137, 143, 234, 122, 79, 74, 106, 93, 218, 111, 240, 46, 179,
  63, 68, 0, 18, 81, 204, 148, 222, 234, 40, 232, 242, 16, 95, 99, 23, 230, 33, 190, 198, 174, 11, 106, 216,
  192, 178, 9, 78, 105, 88, 6, 21, 109, 64, 214, 172, 42, 225, 128, 184, 114, 227, 187, 1, 17, 76, 214, 135,
  3, 34, 148, 200, 10, 67, 18, 61, 235, 115, 226, 3, 172, 142, 149, 169, 11, 74, 64, 4, 111, 24, 148, 141,
  33, 132, 46, 40, 27, 3, 91, 93, 80, 54, 6, 94, 186, 160, 90, 61, 243, 91, 135, 247, 2, 70, 48, 249,
  45, 101, 112, 204, 210, 237, 70, 148, 206, 54, 220, 141, 104, 129, 97, 184, 27, 209, 2, 208, 110, 55, 162, 5,
  160, 221, 110, 68, 11, 142, 37, 134, 146, 69, 56, 152, 139, 253, 18, 27, 88, 174, 128, 45, 40, 12, 8, 90,
  253, 30, 67, 230, 59, 59, 112, 151, 177, 125, 54, 2, 201, 215, 134, 108, 4, 59, 64, 145, 36, 188, 121, 34,
  138, 228, 65, 54, 54, 51, 234, 67, 246, 226, 172, 217, 38, 40, 37, 54, 206, 63, 177, 163, 69, 236, 238, 152,
  184, 85, 169, 60, 55, 17, 76, 223, 164, 186, 145, 159, 56, 81, 213, 242, 48, 107, 28, 228, 38, 48, 35, 154,
  113, 198, 73, 224, 160, 55, 243, 205, 103, 53, 100, 82, 32, 59, 130, 186, 187, 186, 116, 20, 197, 166, 149, 132,
  54, 138, 77, 130, 154, 179, 137, 164, 51, 120, 145, 34, 198, 180, 63, 163, 221, 148, 19, 98, 204, 243, 147, 224,
  62, 82, 74, 175, 132, 37, 160, 161, 225, 128, 219, 188, 21, 108, 132, 39, 74, 9, 247, 221, 8, 109, 233, 223,
  94, 7, 154, 57, 1, 8, 177, 72, 48, 24, 93, 84, 73, 80, 54, 119, 85, 9, 96, 220, 141, 53, 67, 129,
  236, 129, 80, 80, 174, 219, 179, 57, 184, 102, 68, 168, 244, 82, 39, 105, 85, 54, 78, 241, 233, 172, 108, 38,
  26, 242, 35, 183, 65, 79, 178, 58, 178, 232, 191, 221, 132, 116, 209, 187, 135, 140, 31, 129, 129, 195, 130, 226,
  20, 197, 212, 77, 142, 55, 139, 9, 191, 35, 21, 9, 100, 197, 3, 179, 15, 196, 10, 143, 184, 42, 8, 187,
  185, 29, 25, 129, 126, 127, 14, 214, 141, 208, 192, 97, 156, 53, 182, 198, 128, 71, 65, 27, 134, 21, 99, 200,
  146, 4, 231, 95, 184, 175, 24, 75, 83, 137, 216, 46, 146, 166, 214, 194, 241, 36, 77, 54, 235, 57, 39, 150,
  202, 220, 65, 132, 16, 183, 34, 252, 117, 39, 110, 213, 234, 112, 50, 66, 11, 191, 202, 235, 0, 3, 110, 213,
  173, 61, 204, 129, 97, 2, 168, 9, 218, 141, 146, 220, 141, 40, 133, 102, 50, 196, 81, 26, 204, 212, 215, 75,
  56, 185, 115, 206, 48, 84, 230, 9, 50, 87, 63, 66, 90, 1, 94, 163, 135, 85, 12, 237, 188, 192, 49, 49,
  177, 7, 196, 17, 28, 151, 62, 126, 116, 74, 28, 39, 158, 83, 155, 12, 67, 3, 201, 142, 24, 159, 60, 136,
  164, 189, 73, 189, 172, 137, 71, 162, 37, 188, 46, 100, 162, 186, 126, 5, 159, 151, 148, 2, 43, 158, 65, 165,
  224, 148, 133, 122, 35, 196, 88, 90, 231, 51, 97, 177, 14, 104, 88, 3, 196, 162, 154, 196, 39, 121, 126, 1,
  171, 18, 152, 173, 80, 178, 171, 62, 187, 233, 77, 199, 96, 214, 112, 208, 217, 134, 18, 38, 24, 210, 39, 234,
  191, 88, 38, 96, 233, 178, 76, 104, 162, 11, 116, 63, 167, 74, 40, 233, 154, 34, 128, 159, 93, 194, 4, 67,
  186, 60, 140, 24, 203, 46, 216, 219, 114, 205, 2, 120, 206, 110, 222, 118, 179, 245, 221, 188, 190, 90, 85, 74,
  144, 96, 107, 72, 69, 224, 52, 56, 164, 252, 142, 130, 202, 66, 172, 218, 237, 136, 139, 146, 191, 124, 217, 147,
  148, 74, 9, 18, 76, 247, 210, 12, 98, 44, 176, 63, 208, 213, 0, 111, 92, 192, 186, 74, 191, 40, 214, 117,
  255, 47, 43, 65, 50, 97, 130, 33, 61, 208, 142, 211, 160, 144, 114, 233, 57, 226, 13, 3, 91, 150, 144, 166,
  219, 246, 174, 14, 249, 209, 7, 221, 5, 145, 209, 7, 75, 136, 177, 12, 122, 40, 242, 182, 254, 0, 19, 216,
  242, 137, 197, 48, 23, 14, 0, 69, 201, 36, 28, 38, 232, 82, 93, 5, 50, 150, 205, 67, 59, 160, 147, 4,
  132, 75, 227, 146, 121, 208, 69, 203, 129, 182, 64, 120, 166, 139, 38, 115, 40, 43, 65, 198, 186, 116, 98, 140,
  43, 206, 250, 132, 219, 250, 185, 39, 120, 118, 247, 115, 172, 117, 175, 108, 180, 3, 198, 136, 36, 76, 199, 194,
  231, 166, 153, 142, 133, 63, 10, 0, 99, 97, 125, 225, 204, 54, 2, 142, 29, 108, 130, 140, 117, 105, 171, 5,
  24, 107, 214, 147, 248, 79, 112, 181, 161, 254, 238, 153, 55, 66, 187, 221, 51, 167, 245, 240, 186, 164, 96, 57,
  252, 153, 16, 171, 212, 189, 237, 34, 198, 226, 49, 41, 48, 13, 240, 134, 34, 62, 156, 142, 195, 245, 110, 152,
  140, 246, 130, 202, 240, 132, 66, 184, 176, 38, 72, 176, 54, 248, 225, 121, 30, 32, 219, 82, 13, 179, 154, 204,
  180, 200, 242, 40, 99, 246, 221, 229, 177, 21, 123, 185, 203, 99, 178, 38, 24, 5, 18, 12, 233, 210, 61, 98,
  44, 40, 51, 31, 56, 39, 68, 53, 41, 146, 230, 227, 106, 230, 83, 32, 99, 45, 209, 171, 6, 34, 236, 199,
  21, 28, 238, 45, 160, 132, 37, 76, 93, 19, 206, 249, 8, 19, 12, 86, 214, 159, 235, 61, 102, 214, 200, 217,
  12, 237, 2, 4, 76, 152, 96, 72, 251, 105, 29, 149, 181, 114, 191, 201, 118, 181, 237, 202, 146, 237, 58, 82,
  101, 41, 251, 20, 151, 147, 125, 246, 169, 0, 137, 16, 18, 100, 44, 165, 179, 222, 44, 132, 147, 242, 74, 48,
  39, 222, 200, 28, 0, 214, 174, 140, 214, 153, 0, 78, 205, 251, 100, 78, 4, 163, 149, 16, 17, 9, 70, 107,
  205, 110, 13, 17, 140, 86, 194, 85, 28, 24, 53, 165, 229, 20, 48, 3, 58, 211, 1, 10, 201, 171, 188, 1,
  68, 17, 235, 222, 27, 33, 130, 121, 52, 17, 6, 227, 204, 110, 130, 157, 33, 138, 24, 240, 196, 8, 19, 236,
  141, 217, 2, 160, 7, 93, 202, 57, 48, 15, 23, 117, 71, 72, 144, 142, 205, 252, 128, 227, 42, 35, 208, 145,
  97, 116, 249, 167, 83, 7, 80, 248, 176, 6, 133, 4, 89, 5, 148, 84, 22, 50, 214, 165, 213, 118, 96, 172,
  54, 182, 134, 180, 226, 20, 184, 219, 106, 128, 96, 180, 18, 106, 192, 192, 84, 152, 157, 99, 128, 25, 208, 30,
  7, 248, 226, 212, 182, 12, 181, 245, 96, 167, 37, 9, 211, 113, 109, 87, 13, 164, 143, 152, 234, 139, 28, 132,
  227, 237, 90, 0, 64, 92, 0, 87, 140, 48, 171, 88, 185, 13, 196, 77, 173, 244, 38, 4, 11, 150, 167, 40,
  128, 4, 25, 11, 214, 22, 27, 209, 71, 64, 146, 76, 24, 45, 164, 94, 76, 183, 65, 171, 77, 81, 104, 136,
  142, 107, 15, 254, 32, 193, 104, 133, 62, 64, 157, 173, 37, 104, 249, 122, 180, 53, 224, 139, 132, 8, 86, 243,
  161, 14, 207, 71, 64, 18, 47, 12, 16, 11, 183, 75, 0, 255, 143, 225, 80, 73, 136, 96, 73, 111, 217, 242,
  42, 7, 228, 211, 131, 213, 185, 213, 40, 132, 161, 108, 1, 28, 159, 132, 88, 197, 74, 227, 56, 175, 133, 112,
  161, 85, 86, 185, 167, 179, 242, 36, 86, 111, 226, 249, 71, 144, 96, 186, 241, 149, 32, 193, 104, 5, 133, 71,
  58, 222, 90, 250, 76, 66, 4, 51, 153, 164, 148, 232, 56, 126, 103, 3, 9, 204, 227, 161, 9, 130, 66, 24,
  115, 14, 35, 72, 48, 221, 127, 12, 121, 83, 57, 136, 175, 98, 52, 125, 245, 176, 157, 32, 130, 153, 42, 252,
  134, 107, 65, 250, 214, 18, 229, 1, 210, 20, 62, 9, 177, 178, 240, 57, 110, 94, 118, 52, 157, 164, 48, 98,
  130, 24, 236, 56, 35, 118, 190, 178, 140, 240, 192, 104, 129, 172, 7, 198, 242, 47, 156, 196, 219, 154, 86, 239,
  124, 130, 247, 165, 163, 162, 45, 176, 10, 131, 7, 25, 88, 185, 68, 20, 167, 36, 68, 48, 97, 135, 238, 128,
  96, 38, 143, 110, 16, 29, 95, 107, 194, 102, 130, 177, 227, 228, 37, 65, 83, 232, 97, 136, 14, 224, 45, 81,
  112, 213, 201, 180, 214, 200, 65, 218, 48, 127, 131, 61, 10, 221, 10, 186, 85, 207, 187, 224, 88, 109, 222, 117,
  59, 226, 42, 32, 236, 166, 216, 101, 217, 215, 205, 106, 144, 148, 144, 194, 106, 138, 129, 3, 170, 21, 81, 32,
  77, 48, 109, 2, 133, 209, 123, 221, 4, 186, 249, 140, 38, 88, 85, 247, 213, 143, 111, 51, 136, 200, 173, 12,
  231, 237, 222, 26, 94, 242, 236, 66, 18, 156, 181, 204, 214, 25, 240, 121, 185, 194, 211, 129, 145, 178, 180, 102,
  145, 96, 101, 60, 88, 110, 195, 76, 174, 222, 9, 37, 171, 116, 77, 105, 179, 44, 232, 34, 162, 16, 109, 211,
  109, 102, 179, 243, 190, 251, 38, 129, 188, 65, 87, 242, 41, 135, 116, 148, 42, 219, 74, 157, 75, 221, 188, 2,
  132, 58, 178, 210, 16, 30, 136, 103, 193, 21, 193, 248, 203, 166, 8, 138, 123, 86, 61, 78, 91, 162, 178, 122,
  92, 0, 174, 127, 85, 66, 158, 214, 143, 9, 158, 3, 35, 178, 7, 223, 207, 97, 115, 35, 186, 118, 87, 1,
  250, 83, 224, 56, 47, 18, 93, 189, 214, 90, 199, 26, 18, 46, 217, 241, 198, 39, 252, 116, 87, 6, 17, 5,
  176, 170, 17, 78, 226, 238, 122, 194, 165, 246, 225, 245, 130, 218, 52, 194, 159, 5, 1, 218, 143, 224, 94, 116,
  72, 35, 156, 174, 191, 191, 64, 88, 141, 27, 159, 85, 131, 98, 120, 150, 76, 167, 74, 246, 151, 59, 153, 243,
  170, 207, 90, 174, 229, 85, 159, 121, 80, 72, 39, 190, 189, 131, 119, 26, 164, 185, 84, 197, 245, 47, 43, 69,
  104, 175, 131, 241, 172, 165, 193, 125, 212, 218, 141, 168, 140, 86, 21, 146, 136, 156, 179, 174, 242, 75, 7, 199,
  221, 128, 34, 198, 40, 187, 1, 17, 186, 238, 118, 33, 157, 137, 80, 239, 190, 228, 105, 185, 60, 129, 156, 186,
  97, 176, 172, 219, 155, 36, 174, 65, 215, 160, 127, 96, 71, 10, 100, 250, 57, 105, 130, 213, 95, 38, 61, 24,
  187, 198, 172, 7, 192, 118, 169, 147, 180, 132, 146, 168, 178, 229, 201, 122, 150, 101, 167, 88, 10, 179, 34, 155,
  33, 255, 121, 72, 215, 99, 169, 161, 253, 110, 215, 75, 116, 231, 217, 174, 35, 37, 72, 179, 93, 115, 7, 47,
  75, 204, 188, 72, 127, 101, 98, 132, 247, 221, 40, 52, 113, 156, 2, 162, 170, 129, 200, 249, 18, 132, 21, 17,
  76, 37, 33, 182, 9, 18, 38, 226, 253, 71, 148, 134, 234, 95, 77, 113, 101, 230, 24, 145, 73, 160, 70, 8,
  232, 207, 70, 228, 233, 251, 90, 57, 241, 91, 219, 141, 162, 28, 101, 238, 223, 128, 0, 71, 102, 223, 242, 3,
  18, 223, 19, 107, 175, 110, 48, 232, 77, 1, 113, 25, 131, 46, 153, 133, 144, 100, 197, 252, 165, 147, 144, 154,
  212, 76, 57, 243, 172, 183, 79, 139, 115, 36, 9, 225, 113, 52, 252, 12, 130, 205, 232, 37, 96, 57, 41, 133,
  185, 36, 199, 122, 97, 137, 228, 72, 193, 200, 223, 214, 81, 252, 195, 214, 204, 230, 57, 224, 178, 26, 54, 2,
  147, 202, 7, 123, 126, 233, 76, 4, 69, 100, 84, 182, 76, 12, 128, 9, 37, 19, 47, 42, 145, 73, 8, 60,
  211, 248, 170, 186, 24, 117, 67, 142, 204, 196, 249, 87, 141, 138, 98, 18, 213, 121, 151, 133, 144, 44, 90, 112,
  226, 119, 235, 1, 144, 43, 135, 57, 62, 136, 0, 76, 120, 211, 145, 231, 18, 60, 115, 60, 207, 229, 174, 86,
  194, 238, 48, 77, 220, 68, 137, 162, 30, 64, 105, 66, 93, 116, 136, 202, 174, 89, 130, 159, 132, 248, 162, 180,
  38, 34, 208, 61, 36, 18, 126, 96, 21, 8, 101, 252, 188, 42, 201, 250, 168, 38, 80, 32, 137, 209, 121, 50,
  4, 217, 38, 146, 128, 57, 48, 242, 117, 77, 194, 241, 189, 89, 114, 14, 164, 9, 248, 82, 44, 71, 131, 153,
  145, 32, 10, 171, 252, 39, 252, 18, 199, 240, 137, 17, 202, 105, 82, 69, 69, 183, 75, 52, 77, 210, 46, 197,
  111, 98, 202, 35, 168, 53, 65, 91, 59, 199, 125, 215, 200, 80, 141, 90, 92, 212, 231, 63, 160, 238, 9, 148,
  255, 69, 106, 47, 164, 183, 121, 84, 109, 81, 26, 204, 64, 126, 147, 24, 119, 123, 209, 124, 62, 158, 13, 129,
  96, 69, 20, 108, 245, 52, 20, 8, 134, 124, 188, 195, 136, 206, 108, 116, 228, 104, 91, 48, 123, 106, 77, 128,
  96, 207, 220, 53, 46, 194, 89, 46, 40, 178, 133, 179, 212, 218, 106, 234, 214, 79, 3, 97, 209, 173, 127, 194,
  201, 51, 11, 106, 85, 64, 67, 22, 84, 30, 246, 171, 44, 168, 85, 111, 255, 20, 183, 165, 189, 12, 12, 187,
  89, 168, 191, 157, 118, 143, 247, 149, 10, 236, 46, 232, 117, 61, 85, 97, 206, 210, 77, 196, 50, 61, 59, 65,
  255, 110, 26, 60, 232, 137, 158, 50, 248, 173, 75, 24, 101, 180, 10, 151, 96, 75, 152, 179, 25, 214, 189, 241,
  200, 204, 119, 175, 196, 100, 123, 107, 27, 137, 3, 181, 175, 238, 99, 28, 98, 116, 191, 176, 9, 114, 122, 84,
  199, 127, 16, 73, 4, 111, 75, 16, 7, 224, 148, 72, 119, 64, 116, 11, 211, 102, 19, 0, 119, 248, 200, 46,
  240, 221, 197, 75, 33, 5, 79, 27, 154, 54, 252, 95, 147, 241, 78, 247, 191, 90, 102, 209, 110, 130, 150, 54,
  56, 19, 168, 5, 176, 139, 222, 175, 121, 97, 35, 212, 119, 243, 194, 206, 228, 160, 232, 178, 19, 16, 201, 18,
  102, 27, 151, 79, 190, 107, 39, 5, 218, 96, 119, 204, 37, 124, 78, 10, 214, 210, 53, 235, 227, 221, 0, 236,
  111, 115, 179, 166, 98, 124, 9, 101, 63, 135, 93, 85, 157, 224, 5, 187, 234, 8, 31, 230, 159, 0, 56, 43,
  204, 95, 53, 169, 37, 133, 142, 11, 251, 9, 168, 238, 228, 110, 4, 189, 221, 201, 158, 85, 96, 179, 103, 90,
  117, 29, 89, 116, 253, 82, 6, 108, 72, 179, 11, 46, 40, 149, 174, 176, 6, 2, 170, 92, 193, 25, 67, 94,
  185, 190, 39, 179, 170, 114, 253, 93, 154, 124, 41, 196, 44, 144, 177, 241, 120, 19, 48, 14, 190, 113, 64, 9,
  42, 95, 118, 6, 180, 129, 158, 154, 13, 72, 236, 214, 180, 139, 1, 236, 0, 115, 55, 32, 66, 215, 176, 46,
  164, 63, 217, 126, 221, 151, 238, 89, 115, 36, 186, 150, 170, 134, 62, 116, 179, 140, 142, 150, 153, 24, 86, 216,
  181, 227, 213, 205, 146, 30, 54, 208, 106, 69, 128, 212, 55, 69, 150, 93, 229, 33, 252, 236, 160, 205, 215, 231,
  217, 174, 29, 65, 113, 178, 79, 121, 241, 168, 143, 208, 28, 78, 234, 123, 156, 228, 17, 193, 126, 46, 240, 111,
  81, 101, 149, 132, 117, 101, 108, 61, 19, 3, 93, 43, 181, 66, 212, 84, 24, 218, 66, 192, 42, 176, 109, 247,
  39, 132, 160, 163, 214, 39, 112, 36, 30, 80, 202, 165, 253, 220, 132, 205, 56, 2, 25, 100, 35, 180, 129, 224,
  144, 216, 50, 63, 73, 50, 117, 0, 1, 18, 156, 213, 23, 217, 37, 48, 86, 73, 129, 55, 73, 30, 218, 49,
  168, 128, 60, 168, 253, 74, 35, 225, 201, 155, 196, 194, 132, 234, 249, 79, 179, 22, 81, 211, 10, 16, 30, 224,
  6, 86, 121, 124, 9, 148, 239, 57, 184, 5, 44, 171, 207, 229, 104, 73, 104, 188, 75, 205, 239, 131, 160, 183,
  82, 129, 103, 116, 1, 38, 149, 206, 227, 172, 213, 52, 151, 132, 55, 233, 0, 232, 27, 107, 190, 168, 229, 56,
  74, 30, 200, 42, 110, 172, 159, 53, 115, 239, 72, 88, 63, 5, 98, 231, 178, 252, 195, 152, 23, 18, 46, 180,
  97, 236, 20, 125, 87, 53, 180, 106, 132, 214, 140, 150, 102, 35, 232, 89, 77, 109, 194, 161, 21, 111, 146, 20,
  36, 48, 223, 161, 85, 221, 73, 13, 33, 46, 111, 56, 33, 244, 165, 8, 207, 66, 16, 65, 226, 75, 66, 28,
  148, 108, 249, 131, 37, 238, 193, 29, 63, 34, 79, 95, 135, 55, 130, 210, 176, 39, 126, 36, 58, 9, 254, 158,
  150, 127, 160, 157, 39, 27, 146, 164, 138, 110, 60, 144, 133, 215, 246, 246, 70, 2, 211, 212, 151, 162, 3, 166,
  73, 144, 63, 48, 140, 85, 191, 224, 0, 22, 171, 144, 128, 0, 36, 60, 171, 75, 222, 236, 129, 95, 104, 204,
  123, 2, 193, 10, 15, 127, 33, 58, 14, 120, 8, 42, 97, 196, 244, 74, 48, 134, 229, 127, 22, 88, 246, 4,
  76, 42, 241, 159, 112, 82, 153, 141, 148, 161, 40, 13, 12, 64, 59, 73, 102, 9, 130, 68, 120, 206, 214, 78,
  82, 149, 35, 213, 11, 178, 90, 143, 209, 16, 227, 218, 116, 4, 167, 136, 235, 2, 46, 110, 41, 78, 199, 101,
  206, 2, 81, 3, 182, 35, 48, 211, 16, 191, 168, 97, 166, 111, 47, 73, 62, 25, 166, 4, 156, 144, 32, 249,
  94, 222, 70, 75, 210, 132, 26, 89, 96, 162, 91, 168, 227, 117, 136, 116, 55, 127, 180, 38, 165, 224, 246, 89,
  109, 35, 36, 54, 118, 86, 195, 72, 30, 38, 213, 179, 3, 166, 75, 119, 93, 46, 65, 105, 168, 132, 165, 113,
  99, 211, 215, 91, 160, 219, 224, 146, 86, 102, 183, 62, 191, 9, 222, 46, 249, 155, 246, 113, 38, 48, 39, 193,
  59, 45, 191, 121, 65, 200, 195, 135, 243, 238, 51, 198, 233, 46, 88, 123, 145, 30, 214, 33, 127, 118, 171, 235,
  102, 18, 196, 46, 9, 140, 21, 1, 4, 1, 218, 93, 103, 69, 56, 215, 250, 123, 222, 188, 186, 245, 193, 40,
  147, 82, 144, 88, 17, 64, 248, 134, 249, 70, 245, 234, 123, 93, 101, 83, 49, 176, 171, 248, 244, 186, 103, 9,
  139, 149, 89, 101, 43, 94, 2, 98, 172, 126, 223, 102, 88, 153, 70, 179, 9, 240, 249, 134, 101, 67, 49, 100,
  16, 45, 33, 105, 152, 44, 63, 244, 36, 191, 185, 226, 34, 76, 190, 44, 221, 71, 56, 197, 176, 224, 168, 240,
  2, 139, 122, 134, 20, 40, 86, 23, 74, 24, 174, 121, 53, 213, 204, 149, 243, 70, 233, 146, 41, 63, 211, 189,
  149, 88, 66, 170, 200, 128, 194, 138, 229, 225, 98, 137, 26, 205, 102, 29, 73, 207, 110, 132, 82, 2, 50, 221,
  64, 60, 41, 216, 76, 88, 21, 75, 150, 7, 210, 52, 56, 10, 238, 250, 154, 66, 99, 21, 84, 54, 213, 151,
  226, 60, 108, 202, 191, 74, 123, 247, 179, 214, 172, 170, 9, 140, 135, 144, 16, 236, 195, 234, 102, 78, 9, 195,
  159, 205, 32, 48, 145, 192, 60, 76, 34, 168, 103, 126, 198, 205, 199, 211, 181, 144, 0, 144, 165, 251, 3, 11,
  46, 103, 9, 137, 13, 70, 39, 117, 80, 240, 244, 68, 73, 136, 108, 24, 221, 151, 41, 47, 113, 117, 195, 101,
  65, 13, 139, 94, 46, 193, 100, 231, 83, 186, 133, 98, 163, 2, 212, 101, 187, 10, 172, 162, 101, 24, 119, 238,
  227, 190, 176, 242, 51, 18, 242, 37, 32, 13, 91, 218, 140, 89, 30, 156, 14, 86, 223, 216, 160, 9, 180, 220,
  130, 194, 24, 217, 20, 182, 196, 12, 226, 152, 2, 229, 161, 197, 224, 221, 235, 109, 11, 230, 213, 43, 182, 178,
  89, 203, 93, 244, 77, 181, 23, 37, 96, 26, 42, 69, 21, 96, 249, 228, 190, 22, 154, 96, 177, 17, 47, 255,
  134, 20, 125, 160, 119, 180, 27, 227, 128, 202, 21, 9, 228, 174, 251, 245, 76, 128, 239, 208, 26, 56, 0, 223,
  34, 24, 242, 1, 74, 223, 44, 229, 78, 224, 128, 100, 139, 239, 35, 153, 251, 59, 123, 78, 220, 106, 201, 105,
  124, 4, 166, 33, 145, 233, 42, 166, 75, 12, 158, 38, 128, 170, 77, 232, 44, 35, 40, 77, 94, 109, 18, 56,
  166, 239, 155, 191, 2, 148, 146, 167, 88, 33, 97, 177, 226, 153, 92, 78, 98, 21, 22, 209, 24, 147, 189, 172,
  140, 12, 197, 131, 192, 140, 99, 18, 216, 88, 4, 69, 24, 148, 210, 250, 102, 15, 0, 254, 125, 183, 21, 0,
  68, 145, 137, 62, 151, 96, 105, 56, 147, 30, 77, 115, 146, 167, 53, 87, 130, 70, 203, 131, 248, 22, 175, 133,
  0, 106, 71, 18, 152, 135, 25, 178, 147, 160, 154, 175, 132, 59, 17, 82, 97, 227, 196, 227, 28, 168, 166, 248,
  25, 97, 105, 32, 10, 233, 73, 250, 57, 154, 106, 174, 41, 27, 213, 195, 217, 8, 166, 87, 72, 26, 32, 140,
  228, 234, 175, 185, 195, 91, 56, 97, 159, 72, 112, 78, 46, 81, 240, 178, 252, 243, 193, 14, 107, 22, 86, 241,
  204, 152, 165, 251, 19, 191, 155, 132, 196, 234, 54, 15, 33, 66, 97, 178, 54, 105, 128, 127, 117, 173, 7, 0,
  240, 28, 47, 86, 71, 88, 30, 72, 238, 200, 195, 234, 68, 199, 6, 2, 46, 61, 16, 45, 51, 65, 99, 37,
  42, 28, 152, 165, 33, 32, 112, 20, 137, 213, 165, 242, 33, 18, 160, 135, 179, 82, 113, 196, 42, 37, 45, 90,
  128, 85, 108, 43, 71, 0, 171, 216, 80, 158, 144, 128, 105, 112, 175, 76, 14, 242, 150, 158, 64, 97, 4, 166,
  169, 27, 194, 29, 73, 19, 68, 132, 26, 130, 100, 172, 34, 66, 18, 40, 13, 218, 110, 238, 80, 108, 102, 253,
  231, 146, 160, 88, 197, 16, 156, 67, 221, 217, 236, 196, 72, 178, 25, 240, 234, 119, 151, 152, 143, 76, 195, 8,
  172, 69, 244, 214, 105, 90, 172, 166, 200, 230, 48, 14, 180, 13, 124, 39, 96, 119, 203, 242, 172, 162, 216, 96,
  109, 101, 35, 189, 189, 47, 230, 73, 2, 252, 178, 170, 32, 11, 9, 70, 204, 220, 19, 17, 140, 66, 62, 44,
  36, 24, 49, 81, 97, 35, 44, 177, 236, 225, 53, 65, 9, 134, 190, 170, 1, 18, 8, 194, 48, 173, 16, 231,
  197, 213, 58, 87, 158, 208, 29, 106, 53, 156, 34, 168, 229, 106, 88, 26, 229, 205, 180, 112, 138, 93, 146, 171,
  20, 84, 239, 176, 150, 150, 187, 222, 103, 65, 108, 100, 77, 173, 234, 180, 200, 54, 99, 191, 106, 64, 66, 180,
  121, 161, 113, 255, 235, 20, 56, 194, 68, 57, 47, 169, 140, 248, 240, 132, 79, 218, 59, 37, 192, 210, 253, 157,
  4, 175, 14, 181, 225, 194, 119, 45, 169, 238, 89, 238, 130, 34, 100, 107, 212, 149, 178, 78, 123, 199, 196, 250,
  89, 148, 182, 85, 248, 51, 214, 87, 149, 238, 189, 150, 101, 145, 221, 4, 221, 140, 61, 179, 17, 181, 15, 200,
  103, 151, 246, 18, 60, 45, 57, 222, 251, 10, 202, 223, 253, 108, 6, 231, 32, 156, 23, 43, 182, 86, 247, 184,
  66, 75, 252, 110, 60, 237, 12, 225, 19, 60, 7, 171, 242, 114, 187, 209, 94, 0, 30, 116, 237, 110, 100, 143,
  183, 224, 217, 52, 195, 186, 217, 236, 202, 147, 70, 62, 155, 219, 102, 196, 86, 182, 125, 212, 45, 195, 108, 4,
  53, 24, 203, 217, 8, 54, 113, 29, 40, 112, 14, 188, 20, 82, 111, 127, 148, 69, 49, 8, 175, 215, 84, 28,
  30, 94, 239, 159, 231, 108, 130, 101, 154, 25, 242, 214, 245, 199, 22, 170, 227, 242, 122, 136, 200, 42, 37, 48,
  206, 76, 2, 128, 119, 47, 186, 134, 224, 85, 19, 158, 57, 174, 236, 38, 76, 112, 27, 222, 245, 41, 118, 196,
  141, 226, 40, 15, 141, 221, 102, 215, 161, 136, 30, 149, 176, 37, 162, 26, 216, 97, 30, 159, 58, 21, 74, 120,
  31, 124, 158, 106, 54, 87, 236, 98, 21, 15, 203, 254, 212, 58, 209, 205, 101, 208, 92, 171, 235, 197, 70, 142,
  229, 4, 236, 116, 250, 186, 238, 41, 245, 23, 85, 96, 101, 43, 9, 112, 179, 79, 128, 247, 154, 202, 196, 110,
  227, 118, 27, 228, 236, 114, 17, 177, 62, 211, 189, 150, 39, 79, 32, 139, 237, 28, 174, 101, 150, 157, 223, 100,
  168, 44, 80, 132, 89, 241, 35, 218, 207, 162, 202, 253, 187, 78, 61, 101, 32, 101, 249, 116, 111, 233, 166, 248,
  5, 227, 67, 82, 223, 69, 234, 0, 87, 180, 251, 180, 127, 229, 93, 246, 169, 34, 9, 21, 18, 101, 120, 240,
  17, 172, 184, 91, 38, 57, 144, 32, 18, 101, 71, 233, 19, 148, 186, 127, 216, 153, 224, 41, 123, 101, 167, 200,
  4, 123, 101, 193, 9, 233, 88, 176, 112, 61, 9, 42, 24, 26, 101, 51, 200, 160, 142, 138, 203, 44, 13, 12,
  86, 141, 112, 95, 144, 227, 191, 141, 240, 120, 217, 195, 46, 131, 181, 9, 43, 103, 76, 177, 219, 212, 184, 133,
  6, 86, 190, 85, 186, 8, 43, 251, 230, 248, 63, 148, 134, 187, 146, 119, 40, 15, 78, 41, 122, 41, 148, 90,
  68, 9, 194, 11, 205, 95, 160, 35, 148, 94, 179, 90, 37, 208, 77, 53, 76, 182, 139, 100, 104, 222, 195, 41,
  183, 177, 217, 155, 139, 165, 168, 132, 50, 147, 118, 85, 66, 13, 41, 34, 38, 164, 39, 194, 6, 186, 35, 5,
  79, 224, 107, 65, 110, 189, 164, 217, 54, 17, 19, 103, 0, 102, 134, 20, 204, 192, 56, 10, 145, 105, 89, 214,
  214, 17, 216, 135, 238, 243, 91, 184, 224, 134, 45, 202, 179, 247, 175, 210, 64, 73, 160, 86, 156, 34, 218, 57,
  222, 162, 57, 54, 58, 98, 91, 132, 14, 231, 32, 139, 73, 148, 162, 105, 22, 147, 40, 69, 193, 9, 101, 46,
  63, 3, 225, 168, 133, 212, 147, 73, 95, 193, 22, 225, 72, 143, 224, 150, 138, 239, 5, 143, 166, 29, 139, 54,
  223, 141, 145, 3, 152, 105, 4, 184, 56, 159, 41, 56, 205, 137, 182, 209, 45, 148, 147, 220, 164, 131, 19, 196,
  183, 224, 56, 169, 144, 96, 205, 116, 179, 2, 99, 193, 18, 110, 33, 1, 21, 131, 39, 2, 137, 176, 100, 7,
  190, 149, 230, 32, 100, 0, 34, 112, 235, 200, 50, 83, 18, 218, 117, 246, 238, 180, 152, 198, 183, 29, 199, 25,
  154, 60, 153, 109, 161, 52, 5, 39, 253, 160, 112, 214, 248, 185, 131, 231, 203, 195, 254, 54, 218, 217, 173, 18,
  174, 67, 22, 212, 70, 70, 28, 9, 222, 170, 79, 206, 111, 89, 24, 140, 223, 228, 37, 120, 233, 97, 148, 46,
  60, 171, 47, 30, 200, 149, 224, 201, 123, 160, 38, 135, 2, 16, 109, 86, 96, 196, 249, 80, 44, 160, 189, 211,
  71, 115, 157, 54, 164, 15, 81, 94, 161, 18, 0, 201, 90, 65, 29, 1, 162, 152, 175, 117, 94, 52, 153, 165,
  41, 146, 171, 122, 81, 61, 171, 154, 237, 136, 75, 234, 32, 155, 213, 32, 233, 85, 54, 133, 0, 224, 180, 108,
  10, 1, 192, 176, 217, 20, 48, 207, 153, 39, 120, 248, 5, 98, 110, 62, 29, 42, 153, 56, 207, 234, 67, 232,
  58, 71, 161, 148, 138, 243, 150, 214, 106, 82, 172, 204, 113, 56, 173, 106, 224, 210, 112, 218, 238, 1, 97, 19,
  52, 133, 80, 176, 116, 103, 81, 195, 80, 3, 116, 109, 148, 33, 36, 170, 32, 218, 60, 145, 120, 215, 124, 44,
  118, 46, 57, 27, 30, 161, 32, 73, 214, 93, 182, 104, 174, 110, 10, 17, 13, 241, 40, 188, 232, 231, 73, 3,
  155, 13, 197, 94, 35, 85, 209, 138, 128, 240, 204, 162, 93, 165, 34, 159, 77, 241, 103, 242, 32, 123, 252, 3,
  55, 64, 182, 136, 8, 116, 167, 170, 111, 114, 194, 109, 20, 60, 252, 132, 178, 137, 128, 248, 133, 102, 4, 79,
  237, 230, 105, 16, 237, 186, 168, 10, 225, 120, 1, 43, 97, 64, 112, 180, 104, 158, 130, 228, 68, 22, 251, 151,
  156, 179, 108, 251, 168, 29, 47, 217, 162, 187, 150, 15, 178, 69, 123, 101, 85, 101, 3, 169, 150, 195, 155, 224,
  109, 14, 243, 144, 90, 181, 160, 38, 1, 160, 107, 193, 76, 145, 214, 4, 202, 170, 127, 248, 63, 96, 52, 156,
  76, 103, 101, 127, 158, 230, 35, 41, 112, 156, 223, 223, 54, 224, 94, 44, 87, 164, 207, 254, 216, 227, 106, 216,
  133, 137, 58, 153, 157, 66, 40, 234, 217, 88, 135, 244, 56, 46, 120, 222, 238, 132, 93, 224, 112, 97, 30, 226,
  157, 238, 43, 96, 120, 72, 227, 174, 50, 189, 10, 7, 175, 78, 191, 3, 61, 153, 156, 70, 101, 75, 2, 186,
  108, 105, 236, 0, 33, 133, 81, 42, 25, 197, 120, 107, 158, 255, 176, 96, 93, 75, 8, 43, 82, 195, 19, 130,
  107, 235, 76, 208, 238, 101, 150, 93, 127, 198, 13, 251, 210, 222, 45, 75, 207, 82, 72, 130, 102, 85, 137, 78,
  100, 54, 221, 89, 205, 42, 10, 101, 72, 226, 133, 96, 85, 21, 169, 164, 180, 170, 129, 60, 9, 34, 86, 177,
  179, 180, 73, 147, 176, 214, 168, 5, 47, 164, 188, 21, 21, 240, 104, 130, 101, 154, 53, 206, 56, 143, 179, 86,
  234, 123, 36, 152, 218, 211, 141, 18, 217, 12, 2, 163, 153, 148, 121, 220, 207, 206, 77, 192, 142, 247, 119, 135,
  122, 5, 139, 186, 101, 158, 173, 159, 20, 48, 93, 2, 197, 6, 215, 15, 9, 139, 205, 208, 85, 115, 138, 25,
  107, 156, 165, 14, 40, 89, 1, 129, 55, 120, 9, 204, 0, 190, 73, 185, 28, 88, 128, 145, 48, 74, 197, 89,
  196, 38, 181, 102, 144, 103, 81, 226, 137, 78, 84, 194, 33, 208, 189, 35, 236, 208, 9, 222, 82, 156, 224, 61,
  160, 165, 228, 95, 163, 120, 167, 211, 80, 164, 75, 52, 195, 218, 131, 198, 204, 202, 102, 139, 195, 38, 145, 117,
  88, 52, 75, 38, 235, 42, 195, 146, 188, 68, 23, 211, 3, 216, 185, 46, 202, 197, 55, 42, 19, 36, 27, 10,
  149, 83, 49, 226, 186, 181, 126, 241, 16, 63, 53, 171, 155, 136, 30, 180, 247, 106, 156, 253, 206, 19, 48, 45,
  91, 180, 157, 47, 233, 4, 77, 20, 49, 251, 29, 210, 221, 51, 78, 136, 40, 13, 102, 234, 29, 38, 152, 91,
  123, 194, 140, 35, 183, 106, 245, 179, 69, 130, 209, 74, 8, 58, 145, 21, 196, 88, 71, 128, 38, 142, 24, 238,
  46, 77, 20, 179, 147, 250, 137, 151, 212, 89, 78, 27, 32, 22, 240, 84, 119, 65, 78, 6, 51, 164, 74, 24,
  197, 25, 148, 93, 166, 173, 141, 199, 227, 36, 113, 43, 166, 166, 147, 52, 234, 105, 2, 214, 234, 8, 237, 75,
  20, 62, 81, 28, 103, 150, 243, 53, 75, 134, 160, 63, 150, 39, 132, 107, 41, 106, 178, 163, 128, 228, 86, 83,
  32, 45, 182, 90, 239, 36, 1, 61, 75, 158, 121, 144, 232, 99, 225, 239, 51, 13, 210, 113, 95, 97, 115, 96,
  44, 49, 100, 149, 40, 39, 54, 224, 59, 1, 154, 14, 97, 216, 154, 92, 207, 34, 16, 175, 15, 103, 8, 93,
  171, 210, 173, 0, 133, 148, 168, 155, 66, 68, 1, 75, 55, 197, 174, 130, 190, 44, 249, 37, 242, 42, 20, 80,
  28, 29, 95, 212, 203, 92, 24, 176, 51, 149, 155, 129, 166, 235, 41, 191, 129, 81, 80, 95, 130, 4, 3, 163,
  28, 20, 138, 67, 120, 76, 101, 57, 67, 104, 39, 131, 112, 222, 4, 78, 225, 93, 195, 105, 128, 179, 75, 152,
  96, 116, 3, 204, 67, 5, 235, 190, 127, 235, 194, 103, 54, 215, 17, 214, 131, 122, 53, 160, 204, 99, 150, 226,
  239, 72, 246, 197, 101, 51, 182, 112, 133, 118, 165, 31, 225, 9, 194, 101, 24, 81, 144, 91, 17, 180, 158, 101,
  217, 30, 168, 242, 204, 42, 61, 16, 134, 148, 77, 33, 226, 134, 52, 155, 34, 40, 208, 93, 54, 69, 80, 120,
  188, 234, 241, 60, 81, 158, 213, 227, 133, 54, 140, 75, 144, 96, 250, 177, 27, 110, 215, 47, 225, 180, 15, 59,
  229, 9, 54, 26, 230, 19, 48, 32, 164, 107, 151, 168, 3, 162, 9, 18, 140, 151, 26, 75, 164, 143, 86, 38,
  142, 85, 234, 182, 151, 16, 187, 72, 127, 246, 213, 119, 159, 94, 202, 226, 239, 62, 109, 15, 59, 104, 130, 4,
  67, 10, 243, 234, 250, 171, 208, 41, 122, 184, 183, 128, 206, 160, 48, 14, 230, 85, 2, 97, 83, 27, 37, 252,
  194, 159, 103, 229, 58, 140, 48, 193, 116, 183, 75, 35, 126, 233, 58, 235, 67, 204, 208, 127, 22, 200, 4, 9,
  134, 29, 193, 28, 19, 204, 106, 80, 138, 232, 47, 213, 15, 134, 221, 201, 8, 86, 177, 186, 147, 17, 12, 120,
  102, 125, 194, 33, 248, 174, 96, 158, 173, 27, 96, 91, 238, 221, 84, 234, 48, 237, 81, 187, 37, 91, 217, 33,
  148, 1, 203, 178, 37, 75, 202, 231, 37, 200, 173, 168, 217, 1, 167, 212, 213, 207, 155, 119, 121, 186, 131, 53,
  239, 242, 152, 37, 207, 148, 229, 49, 186, 8, 79, 130, 73, 130, 187, 242, 65, 54, 230, 90, 32, 161, 18, 32,
  137, 110, 0, 214, 207, 95, 92, 197, 57, 179, 41, 133, 83, 236, 118, 17, 140, 156, 99, 232, 54, 23, 142, 82,
  61, 2, 61, 219, 95, 5, 178, 91, 203, 182, 37, 64, 151, 29, 199, 87, 59, 10, 36, 152, 169, 161, 197, 83,
  10, 104, 198, 69, 178, 101, 63, 84, 145, 101, 115, 123, 26, 95, 29, 33, 130, 161, 67, 34, 78, 67, 8, 79,
  49, 147, 178, 22, 109, 49, 239, 196, 113, 109, 94, 135, 45, 32, 152, 221, 114, 58, 68, 48, 90, 9, 83, 73,
  136, 142, 85, 240, 89, 19, 29, 147, 125, 115, 194, 128, 185, 103, 200, 14, 226, 220, 61, 218, 144, 4, 72, 194,
  64, 206, 14, 75, 200, 208, 12, 85, 134, 40, 152, 105, 164, 128, 50, 229, 24, 84, 106, 144, 177, 70, 31, 142,
  242, 60, 32, 36, 188, 128, 121, 32, 42, 40, 6, 202, 190, 89, 123, 136, 162, 97, 231, 136, 252, 4, 82, 176,
  86, 170, 14, 26, 66, 100, 58, 50, 188, 199, 1, 254, 234, 71, 160, 96, 88, 74, 181, 16, 191, 124, 42, 119,
  192, 137, 250, 124, 74, 40, 33, 45, 20, 66, 10, 223, 184, 219, 121, 252, 219, 8, 210, 135, 214, 166, 39, 158,
  203, 77, 154, 66, 140, 181, 69, 37, 2, 71, 144, 36, 178, 121, 161, 252, 132, 184, 135, 142, 108, 158, 68, 16,
  57, 56, 194, 220, 74, 103, 173, 9, 7, 4, 169, 105, 83, 82, 125, 97, 136, 238, 9, 220, 89, 81, 88, 225,
  186, 39, 232, 216, 73, 171, 216, 154, 226, 192, 146, 32, 193, 146, 98, 69, 1, 86, 94, 28, 203, 207, 170, 119,
  129, 198, 141, 193, 132, 167, 160, 14, 9, 16, 225, 208, 53, 123, 99, 77, 109, 231, 236, 74, 179, 99, 109, 191,
  155, 7, 69, 65, 24, 144, 16, 171, 108, 3, 174, 195, 149, 155, 131, 214, 65, 211, 208, 189, 92, 134, 197, 170,
  52, 5, 209, 4, 241, 108, 32, 247, 44, 34, 24, 58, 63, 220, 68, 199, 125, 153, 4, 72, 120, 96, 38, 147,
  78, 224, 192, 36, 0, 13, 3, 40, 148, 3, 53, 75, 115, 96, 240, 104, 239, 136, 184, 85, 171, 104, 59, 236,
  139, 112, 2, 22, 144, 111, 160, 160, 23, 152, 5, 64, 229, 130, 0, 190, 221, 131, 126, 0, 164, 42, 116, 143,
  1, 136, 162, 157, 51, 74, 129, 244, 225, 238, 37, 4, 135, 208, 20, 15, 145, 174, 158, 169, 165, 135, 42, 98,
  132, 89, 230, 36, 76, 31, 1, 73, 151, 128, 53, 85, 147, 160, 28, 205, 142, 133, 241, 83, 98, 122, 220, 90,
  62, 130, 4, 243, 71, 41, 140, 8, 102, 115, 112, 214, 80, 176, 0, 208, 217, 137, 42, 100, 110, 18, 233, 202,
  39, 162, 208, 72, 125, 107, 201, 15, 137, 78, 56, 119, 151, 99, 54, 84, 10, 110, 191, 186, 166, 20, 188, 240,
  45, 130, 6, 36, 150, 253, 105, 8, 166, 113, 23, 12, 115, 68, 130, 152, 96, 23, 0, 81, 79, 15, 39, 74,
  104, 241, 216, 159, 86, 253, 138, 20, 184, 121, 171, 18, 202, 51, 192, 159, 205, 42, 160, 4, 175, 219, 17, 151,
  220, 7, 9, 207, 193, 79, 226, 97, 220, 139, 207, 99, 11, 94, 137, 74, 91, 239, 186, 43, 9, 40, 87, 150,
  0, 75, 15, 13, 84, 192, 201, 135, 108, 118, 16, 61, 158, 6, 190, 190, 75, 40, 238, 195, 81, 119, 118, 68,
  10, 4, 10, 26, 81, 83, 220, 236, 67, 80, 67, 39, 69, 179, 150, 218, 51, 136, 118, 27, 128, 45, 201, 45,
  161, 153, 219, 118, 26, 72, 195, 79, 126, 48, 169, 105, 202, 147, 252, 65, 55, 179, 154, 255, 242, 110, 94, 79,
  194, 163, 21, 56, 155, 115, 8, 107, 179, 126, 241, 210, 253, 118, 243, 182, 214, 110, 238, 114, 148, 171, 194, 219,
  229, 136, 229, 1, 107, 130, 103, 250, 226, 161, 75, 217, 187, 87, 229, 218, 178, 169, 110, 68, 168, 38, 184, 94,
  102, 72, 178, 129, 148, 63, 223, 6, 2, 41, 143, 136, 36, 105, 170, 16, 207, 172, 216, 141, 113, 96, 231, 59,
  28, 104, 172, 188, 184, 9, 204, 65, 56, 186, 114, 218, 230, 48, 171, 97, 210, 207, 61, 87, 213, 187, 233, 116,
  33, 52, 118, 63, 63, 154, 88, 236, 126, 238, 238, 106, 56, 194, 49, 231, 89, 237, 129, 103, 14, 70, 52, 183,
  112, 51, 77, 77, 246, 18, 210, 212, 69, 42, 71, 56, 7, 75, 242, 50, 120, 14, 198, 205, 183, 58, 19, 114,
  176, 10, 18, 39, 28, 42, 3, 80, 194, 43, 17, 221, 98, 233, 119, 91, 4, 227, 115, 116, 194, 9, 162, 134,
  174, 37, 139, 109, 203, 97, 30, 173, 251, 73, 81, 136, 136, 1, 197, 224, 145, 130, 167, 95, 253, 166, 212, 142,
  46, 165, 192, 11, 1, 106, 22, 87, 28, 16, 129, 153, 101, 57, 32, 90, 116, 190, 112, 192, 170, 93, 0, 101,
  229, 31, 38, 89, 73, 144, 165, 57, 204, 15, 33, 41, 227, 7, 52, 185, 6, 147, 205, 200, 159, 6, 209, 16,
  97, 149, 130, 85, 188, 248, 68, 159, 177, 247, 162, 155, 190, 46, 60, 92, 20, 135, 97, 244, 46, 161, 143, 37,
  128, 154, 28, 52, 168, 118, 211, 13, 117, 177, 51, 129, 149, 0, 21, 129, 20, 85, 193, 96, 254, 57, 251, 20,
  222, 11, 81, 182, 168, 8, 51, 209, 108, 81, 17, 240, 27, 217, 64, 113, 65, 215, 73, 80, 197, 38, 247, 103,
  193, 86, 136, 38, 157, 128, 136, 11, 248, 112, 14, 112, 24, 245, 102, 142, 132, 2, 202, 12, 134, 54, 192, 33,
  191, 87, 1, 88, 11, 24, 179, 177, 72, 48, 67, 255, 170, 71, 80, 54, 65, 3, 231, 66, 148, 138, 66, 31,
  4, 140, 32, 245, 154, 62, 66, 19, 155, 94, 205, 30, 53, 73, 137, 251, 0, 194, 63, 49, 230, 213, 17, 218,
  141, 87, 153, 111, 48, 54, 221, 149, 221, 80, 26, 182, 12, 132, 147, 64, 210, 209, 192, 45, 97, 8, 218, 40,
  200, 9, 240, 175, 109, 252, 148, 181, 167, 112, 231, 187, 4, 42, 193, 70, 200, 85, 152, 213, 80, 131, 198, 36,
  32, 55, 218, 34, 180, 9, 131, 126, 110, 34, 33, 20, 178, 29, 76, 195, 181, 96, 54, 130, 75, 194, 144, 156,
  79, 87, 157, 48, 34, 32, 160, 22, 192, 55, 25, 149, 38, 26, 231, 60, 246, 199, 35, 60, 202, 240, 12, 218,
  113, 119, 94, 29, 231, 10, 149, 2, 132, 96, 29, 225, 149, 30, 134, 96, 69, 10, 70, 224, 181, 31, 6, 26,
  158, 98, 197, 8, 73, 242, 12, 82, 165, 213, 32, 136, 198, 90, 93, 76, 162, 30, 24, 73, 112, 51, 127, 98,
  107, 130, 6, 253, 204, 140, 64, 228, 233, 59, 80, 14, 145, 220, 23, 187, 98, 100, 71, 108, 17, 160, 183, 143,
  114, 30, 223, 242, 217, 29, 120, 128, 110, 19, 184, 198, 1, 35, 82, 113, 78, 176, 146, 216, 194, 60, 244, 191,
  98, 39, 33, 154, 139, 137, 179, 14, 5, 123, 37, 224, 12, 9, 86, 235, 141, 17, 18, 12, 233, 252, 197, 9,
  202, 79, 129, 224, 44, 16, 55, 238, 163, 237, 1, 210, 220, 3, 26, 79, 240, 228, 93, 163, 16, 192, 76, 178,
  39, 208, 138, 209, 36, 253, 173, 123, 4, 39, 150, 164, 109, 45, 203, 92, 216, 210, 56, 142, 147, 60, 198, 171,
  35, 191, 15, 60, 59, 241, 104, 29, 65, 5, 3, 40, 93, 141, 126, 61, 29, 1, 41, 108, 86, 202, 79, 170,
  106, 80, 2, 140, 36, 100, 179, 36, 201, 4, 176, 180, 179, 64, 65, 222, 91, 200, 197, 242, 44, 39, 131, 63,
  213, 38, 120, 111, 19, 113, 202, 33, 193, 94, 97, 92, 37, 130, 189, 50, 139, 43, 17, 213, 234, 94, 112, 20,
  112, 124, 112, 22, 116, 73, 87, 246, 214, 211, 182, 242, 178, 178, 154, 80, 97, 60, 34, 244, 116, 194, 120, 206,
  88, 78, 116, 165, 53, 155, 56, 167, 232, 214, 15, 173, 34, 218, 5, 239, 25, 216, 160, 235, 251, 80, 251, 65,
  119, 65, 195, 73, 78, 138, 174, 86, 198, 160, 74, 93, 75, 0, 37, 5, 186, 245, 207, 32, 47, 135, 193, 155,
  144, 49, 162, 232, 202, 14, 236, 162, 18, 214, 58, 110, 126, 52, 188, 2, 153, 48, 95, 87, 138, 65, 180, 83,
  138, 112, 112, 97, 126, 80, 93, 240, 240, 155, 104, 187, 210, 14, 249, 149, 119, 255, 208, 126, 56, 167, 8, 175,
  24, 44, 124, 92, 174, 63, 16, 4, 188, 252, 191, 99, 237, 110, 217, 183, 241, 206, 251, 137, 112, 240, 188, 146,
  149, 97, 240, 204, 109, 71, 195, 199, 97, 212, 225, 85, 84, 223, 5, 165, 159, 236, 162, 250, 99, 188, 19, 6,
  133, 209, 44, 56, 172, 116, 200, 75, 126, 56, 144, 85, 229, 33, 139, 46, 213, 177, 203, 205, 93, 240, 196, 108,
  71, 187, 200, 125, 65, 236, 100, 51, 212, 226, 102, 207, 226, 120, 37, 92, 83, 197, 209, 244, 213, 83, 162, 219,
  46, 7, 146, 67, 214, 111, 52, 124, 80, 10, 109, 13, 183, 89, 171, 93, 200, 149, 58, 228, 186, 147, 71, 18,
  148, 119, 39, 231, 49, 251, 174, 232, 242, 136, 95, 231, 217, 173, 47, 202, 232, 160, 11, 190, 178, 10, 127, 23,
  60, 46, 6, 254, 110, 125, 92, 248, 203, 21, 213, 119, 135, 33, 113, 179, 168, 46, 1, 6, 117, 67, 184, 207,
  93, 238, 130, 194, 72, 249, 210, 5, 239, 30, 27, 204, 36, 187, 16, 224, 184, 79, 88, 110, 254, 202, 193, 114,
  240, 203, 130, 108, 97, 170, 90, 239, 156, 194, 245, 105, 161, 147, 132, 235, 195, 60, 89, 171, 168, 222, 114, 246,
  187, 220, 93, 4, 168, 147, 173, 139, 45, 110, 121, 117, 23, 91, 220, 114, 156, 174, 174, 27, 63, 96, 18, 97,
  170, 238, 75, 45, 195, 89, 220, 255, 88, 82, 116, 169, 230, 141, 224, 11, 91, 98, 230, 96, 211, 85, 202, 178,
  103, 185, 251, 52, 37, 247, 29, 137, 85, 171, 40, 116, 3, 39, 38, 107, 173, 71, 63, 76, 89, 109, 29, 48,
  43, 88, 91, 22, 144, 236, 44, 13, 214, 68, 193, 188, 136, 78, 92, 8, 44, 7, 179, 177, 136, 88, 5, 130,
  153, 157, 68, 53, 10, 179, 113, 206, 225, 173, 240, 184, 96, 35, 210, 176, 101, 198, 157, 126, 220, 95, 141, 28,
  189, 242, 152, 154, 167, 29, 121, 54, 92, 220, 201, 142, 235, 37, 133, 74, 140, 165, 129, 88, 4, 193, 132, 181,
  6, 60, 48, 241, 167, 22, 107, 213, 71, 188, 121, 161, 231, 73, 37, 172, 226, 114, 103, 209, 24, 37, 224, 156,
  207, 36, 201, 214, 88, 170, 235, 36, 133, 208, 189, 204, 158, 200, 144, 198, 219, 14, 209, 253, 28, 158, 24, 146,
  99, 141, 64, 37, 231, 31, 16, 244, 29, 136, 48, 193, 12, 12, 84, 225, 228, 61, 122, 137, 30, 201, 190, 91,
  122, 42, 95, 125, 7, 62, 203, 180, 74, 92, 27, 199, 150, 68, 214, 6, 203, 129, 179, 238, 173, 18, 7, 132,
  18, 213, 2, 211, 134, 94, 170, 40, 173, 149, 118, 79, 100, 3, 254, 41, 26, 216, 121, 13, 250, 170, 6, 90,
  216, 42, 2, 132, 36, 203, 3, 44, 61, 155, 211, 178, 111, 4, 173, 226, 173, 87, 170, 178, 205, 131, 240, 146,
  119, 72, 164, 150, 6, 55, 142, 226, 68, 157, 201, 65, 97, 45, 246, 127, 242, 199, 98, 69, 62, 222, 142, 228,
  248, 162, 15, 208, 50, 175, 156, 168, 152, 108, 32, 88, 225, 140, 182, 60, 176, 90, 155, 72, 37, 96, 131, 22,
  187, 111, 177, 52, 205, 170, 128, 30, 89, 134, 15, 157, 21, 1, 202, 19, 189, 232, 4, 35, 25, 151, 242, 156,
  132, 149, 106, 94, 137, 103, 97, 30, 98, 8, 33, 35, 93, 117, 29, 25, 116, 170, 12, 90, 74, 184, 54, 99,
  135, 126, 253, 39, 169, 38, 181, 55, 201, 24, 229, 22, 228, 212, 176, 121, 70, 57, 80, 70, 51, 33, 109, 184,
  170, 9, 169, 86, 250, 183, 144, 187, 60, 121, 92, 171, 64, 10, 83, 9, 31, 79, 132, 195, 210, 114, 49, 148,
  238, 94, 204, 216, 71, 20, 220, 94, 13, 110, 196, 136, 242, 103, 16, 253, 141, 80, 61, 250, 117, 64, 40, 21,
  15, 82, 37, 214, 26, 166, 64, 227, 179, 84, 7, 206, 74, 100, 209, 210, 186, 173, 239, 162, 245, 145, 233, 215,
  69, 107, 16, 45, 173, 164, 139, 178, 91, 78, 72, 119, 208, 39, 52, 245, 174, 221, 178, 156, 231, 93, 46, 52,
  132, 143, 186, 205, 150, 32, 243, 83, 116, 111, 185, 71, 101, 232, 106, 29, 141, 126, 149, 5, 69, 168, 147, 55,
  139, 22, 139, 141, 76, 69, 245, 86, 9, 197, 240, 170, 13, 211, 47, 42, 85, 175, 59, 37, 142, 170, 227, 120,
  229, 176, 84, 189, 238, 44, 128, 165, 232, 250, 9, 21, 225, 223, 109, 195, 236, 156, 182, 43, 185, 40, 130, 68,
  119, 65, 47, 135, 227, 137, 238, 173, 166, 198, 163, 93, 180, 187, 32, 70, 186, 161, 52, 69, 142, 80, 100, 209,
  207, 80, 33, 234, 54, 114, 202, 175, 210, 101, 235, 76, 254, 168, 155, 161, 138, 212, 22, 69, 246, 86, 140, 87,
  95, 239, 193, 0, 116, 145, 221, 24, 5, 227, 195, 186, 49, 42, 81, 117, 76, 116, 253, 16, 197, 202, 14, 7,
  232, 142, 62, 218, 53, 69, 108, 196, 64, 162, 219, 25, 102, 24, 98, 151, 109, 245, 82, 183, 137, 110, 220, 170,
  186, 160, 89, 218, 9, 176, 147, 171, 62, 153, 187, 132, 87, 132, 253, 252, 140, 36, 42, 131, 210, 214, 16, 86,
  6, 47, 32, 82, 184, 12, 106, 167, 153, 67, 25, 148, 54, 118, 75, 138, 174, 43, 63, 16, 89, 97, 12, 20,
  136, 41, 202, 104, 130, 218, 136, 150, 65, 1, 106, 221, 154, 168, 214, 24, 29, 193, 144, 93, 56, 150, 70, 54,
  203, 60, 229, 245, 247, 68, 183, 6, 129, 34, 156, 44, 20, 247, 211, 72, 93, 244, 185, 249, 0, 36, 186, 18,
  69, 83, 134, 103, 237, 50, 112, 18, 167, 200, 30, 12, 144, 149, 220, 61, 26, 84, 130, 168, 59, 112, 37, 240,
  72, 55, 144, 17, 155, 29, 137, 234, 173, 166, 166, 23, 202, 91, 175, 214, 45, 71, 166, 198, 63, 81, 148, 19,
  205, 5, 185, 253, 67, 130, 25, 58, 180, 33, 209, 213, 2, 92, 78, 93, 202, 221, 246, 234, 51, 73, 22, 229,
  75, 247, 236, 42, 132, 111, 194, 141, 78, 8, 196, 248, 248, 133, 225, 193, 243, 144, 78, 8, 161, 211, 236, 12,
  1, 137, 42, 196, 215, 13, 202, 14, 91, 72, 101, 164, 139, 201, 253, 68, 126, 22, 19, 207, 101, 0, 101, 194,
  158, 236, 229, 35, 218, 37, 121, 84, 83, 157, 35, 204, 222, 132, 17, 105, 253, 139, 128, 34, 233, 198, 182, 231,
  96, 160, 189, 181, 120, 240, 158, 249, 131, 80, 219, 1, 209, 125, 44, 71, 109, 146, 44, 38, 136, 130, 188, 83,
  27, 4, 162, 179, 88, 102, 33, 162, 234, 227, 200, 46, 142, 246, 28, 169, 222, 42, 17, 237, 91, 229, 196, 83,
  101, 41, 203, 73, 199, 224, 224, 68, 214, 15, 16, 192, 170, 42, 122, 150, 24, 226, 85, 244, 223, 210, 246, 37,
  186, 126, 208, 221, 134, 117, 49, 81, 143, 95, 146, 80, 250, 241, 33, 88, 78, 147, 198, 32, 240, 159, 36, 123,
  75, 104, 119, 83, 246, 150, 80, 141, 221, 44, 202, 50, 64, 255, 213, 133, 238, 161, 213, 73, 162, 40, 243, 200,
  153, 14, 253, 15, 214, 100, 65, 221, 21, 21, 46, 66, 210, 64, 81, 133, 141, 228, 10, 255, 76, 152, 37, 241,
  172, 82, 167, 13, 34, 24, 169, 165, 38, 68, 48, 67, 127, 224, 73, 162, 152, 120, 190, 106, 8, 173, 249, 208,
  124, 38, 153, 100, 118, 98, 14, 164, 34, 160, 81, 129, 36, 138, 73, 212, 65, 214, 207, 36, 177, 210, 44, 80,
  186, 36, 201, 206, 28, 155, 48, 133, 23, 38, 170, 116, 224, 85, 30, 59, 107, 136, 66, 58, 255, 65, 95, 116,
  189, 51, 146, 181, 241, 109, 130, 47, 107, 99, 245, 161, 120, 54, 118, 229, 155, 251, 137, 42, 166, 115, 24, 68,
  213, 51, 110, 138, 88, 170, 9, 165, 224, 154, 79, 68, 81, 186, 199, 239, 48, 90, 7, 135, 123, 134, 18, 133,
  85, 114, 110, 34, 140, 73, 244, 137, 235, 151, 33, 194, 214, 100, 230, 89, 69, 97, 40, 35, 194, 70, 2, 199,
  139, 108, 121, 204, 190, 232, 0, 34, 66, 16, 2, 40, 233, 210, 245, 19, 193, 23, 22, 20, 148, 79, 190, 60,
  27, 214, 86, 65, 25, 45, 169, 157, 203, 50, 168, 175, 170, 108, 37, 89, 186, 121, 8, 119, 186, 1, 216, 119,
  149, 118, 31, 7, 68, 218, 239, 38, 56, 133, 96, 217, 181, 57, 41, 248, 135, 34, 187, 132, 195, 208, 80, 215,
  239, 99, 155, 181, 110, 222, 75, 220, 72, 221, 217, 111, 182, 118, 43, 186, 16, 104, 71, 116, 119, 177, 169, 119,
  37, 236, 90, 138, 91, 16, 222, 141, 2, 68, 245, 188, 59, 78, 62, 22, 51, 69, 248, 81, 215, 159, 243, 178,
  169, 23, 196, 119, 229, 4, 218, 74, 7, 202, 17, 155, 78, 28, 81, 116, 65, 50, 207, 82, 239, 10, 178, 105,
  11, 218, 157, 189, 4, 57, 164, 171, 212, 104, 41, 231, 132, 23, 211, 226, 157, 213, 110, 128, 4, 39, 225, 93,
  187, 59, 41, 58, 42, 178, 152, 108, 168, 110, 116, 253, 22, 183, 208, 233, 10, 229, 117, 129, 26, 126, 10, 34,
  241, 60, 28, 200, 38, 107, 55, 69, 246, 81, 63, 41, 164, 46, 19, 134, 165, 91, 217, 104, 125, 74, 171, 178,
  209, 14, 4, 28, 76, 132, 49, 65, 32, 89, 10, 15, 189, 38, 188, 28, 230, 51, 7, 61, 126, 162, 59, 249,
  105, 53, 127, 215, 39, 68, 102, 220, 44, 237, 4, 240, 163, 20, 221, 37, 54, 146, 216, 187, 216, 180, 158, 123,
  117, 23, 125, 146, 193, 233, 146, 199, 136, 30, 117, 210, 93, 226, 35, 18, 172, 11, 90, 133, 98, 125, 56, 44,
  240, 130, 211, 176, 214, 122, 241, 119, 97, 12, 193, 111, 218, 195, 168, 88, 78, 239, 132, 33, 137, 206, 53, 162,
  200, 98, 18, 181, 203, 220, 125, 84, 245, 250, 162, 75, 189, 185, 202, 121, 216, 0, 254, 158, 34, 138, 46, 38,
  242, 165, 33, 221, 95, 180, 179, 218, 195, 67, 203, 134, 201, 119, 31, 121, 144, 6, 149, 216, 54, 122, 236, 107,
  91, 109, 180, 106, 104, 139, 162, 11, 50, 134, 214, 121, 119, 76, 160, 159, 183, 110, 87, 193, 19, 15, 221, 220,
  89, 35, 8, 38, 170, 90, 126, 78, 142, 74, 33, 244, 125, 53, 216, 65, 47, 60, 22, 67, 34, 197, 36, 170,
  213, 0, 184, 150, 216, 234, 25, 113, 170, 141, 120, 7, 36, 24, 53, 63, 199, 18, 217, 194, 190, 177, 139, 170,
  90, 158, 58, 132, 76, 132, 151, 112, 162, 152, 8, 47, 81, 84, 202, 172, 133, 64, 108, 2, 158, 68, 91, 224,
  241, 53, 59, 80, 42, 121, 219, 59, 24, 139, 124, 82, 39, 36, 13, 209, 162, 188, 73, 178, 40, 125, 68, 178,
  84, 181, 252, 76, 56, 52, 66, 232, 246, 106, 224, 75, 224, 64, 242, 77, 194, 202, 68, 170, 10, 17, 241, 197,
  185, 200, 185, 137, 232, 121, 27, 167, 131, 207, 179, 105, 86, 161, 145, 96, 204, 182, 66, 147, 100, 209, 151, 9,
  60, 182, 98, 34, 246, 112, 254, 75, 187, 90, 217, 254, 183, 103, 87, 103, 254, 72, 182, 198, 203, 54, 147, 108,
  108, 224, 243, 36, 89, 78, 218, 94, 27, 71, 170, 152, 108, 96, 32, 86, 33, 252, 140, 234, 173, 162, 188, 141,
  129, 56, 82, 61, 255, 212, 76, 33, 123, 94, 29, 9, 127, 85, 75, 137, 245, 57, 146, 234, 45, 17, 175, 66,
  74, 113, 187, 220, 235, 81, 68, 78, 135, 132, 210, 42, 44, 34, 16, 144, 200, 186, 18, 96, 72, 154, 61, 40,
  84, 40, 112, 98, 8, 221, 191, 153, 61, 73, 33, 26, 88, 3, 146, 147, 220, 47, 131, 36, 215, 31, 255, 4,
  85, 144, 36, 254, 178, 246, 19, 193, 116, 235, 111, 32, 58, 190, 214, 132, 55, 225, 20, 198, 17, 237, 98, 119,
  158, 131, 0, 5, 77, 19, 198, 255, 108, 137, 234, 249, 216, 165, 80, 63, 147, 221, 75, 85, 70, 178, 183, 68,
  69, 221, 71, 253, 208, 136, 112, 16, 154, 132, 109, 44, 48, 146, 93, 120, 198, 216, 48, 187, 144, 140, 220, 121,
  54, 54, 191, 104, 86, 137, 170, 150, 159, 22, 68, 213, 132, 81, 45, 137, 39, 162, 16, 220, 147, 154, 223, 164,
  74, 127, 157, 35, 105, 106, 91, 146, 41, 209, 133, 32, 64, 113, 7, 121, 246, 13, 254, 1, 77, 116, 158, 123,
  139, 243, 37, 4, 41, 147, 164, 60, 232, 82, 20, 217, 1, 143, 209, 129, 115, 82, 148, 49, 165, 27, 178, 42,
  15, 82, 1, 41, 19, 46, 182, 116, 214, 43, 140, 182, 47, 190, 78, 69, 212, 66, 119, 134, 86, 169, 169, 202,
  91, 42, 214, 205, 221, 4, 8, 187, 9, 206, 116, 68, 118, 109, 78, 170, 24, 165, 168, 162, 223, 224, 68, 90,
  229, 211, 29, 120, 43, 91, 129, 250, 244, 104, 87, 178, 234, 86, 217, 18, 101, 98, 177, 171, 242, 59, 170, 104,
  125, 141, 105, 33, 58, 246, 94, 41, 151, 37, 9, 227, 203, 134, 248, 39, 44, 90, 209, 165, 189, 111, 64, 190,
  27, 45, 30, 67, 99, 247, 94, 149, 215, 191, 174, 100, 101, 53, 211, 221, 5, 190, 181, 238, 43, 162, 40, 159,
  17, 9, 70, 43, 8, 108, 45, 175, 30, 23, 96, 163, 147, 117, 35, 78, 210, 36, 27, 202, 134, 98, 25, 69,
  150, 54, 148, 12, 210, 110, 180, 5, 68, 241, 89, 28, 78, 73, 140, 179, 107, 86, 25, 131, 78, 116, 11, 63,
  160, 184, 204, 142, 137, 229, 162, 146, 125, 42, 29, 231, 136, 36, 11, 77, 32, 209, 121, 214, 130, 114, 237, 143,
  108, 52, 17, 16, 112, 89, 82, 111, 222, 16, 37, 178, 177, 147, 18, 101, 117, 141, 2, 39, 94, 45, 137, 194,
  252, 233, 167, 82, 133, 57, 116, 85, 180, 234, 179, 165, 19, 112, 21, 38, 71, 34, 245, 40, 204, 164, 17, 0,
  37, 86, 76, 90, 156, 100, 148, 252, 187, 247, 154, 42, 179, 64, 162, 179, 146, 214, 239, 31, 134, 221, 5, 53,
  76, 94, 64, 34, 28, 123, 202, 117, 100, 56, 93, 208, 1, 19, 137, 46, 122, 31, 213, 42, 221, 116, 72, 131,
  13, 40, 178, 233, 176, 72, 89, 100, 253, 210, 166, 146, 239, 86, 96, 110, 198, 210, 181, 244, 21, 16, 142, 162,
  26, 155, 192, 50, 98, 85, 133, 136, 198, 195, 236, 211, 210, 84, 33, 217, 146, 151, 166, 159, 73, 170, 152, 76,
  193, 210, 75, 49, 137, 114, 184, 27, 66, 63, 19, 109, 64, 18, 135, 11, 167, 137, 68, 58, 239, 231, 237, 37,
  142, 73, 220, 182, 100, 226, 86, 246, 77, 203, 68, 48, 148, 154, 102, 36, 186, 177, 241, 70, 116, 104, 49, 73,
  127, 101, 28, 105, 234, 33, 175, 17, 208, 132, 208, 116, 208, 242, 7, 161, 236, 235, 0, 73, 181, 198, 99, 194,
  192, 157, 84, 82, 201, 246, 172, 242, 48, 128, 53, 89, 21, 69, 248, 6, 146, 84, 181, 248, 5, 203, 183, 106,
  121, 252, 74, 15, 132, 112, 230, 117, 110, 40, 107, 78, 227, 219, 72, 21, 66, 178, 85, 67, 231, 9, 126, 175,
  207, 194, 205, 126, 23, 190, 73, 178, 152, 210, 1, 134, 104, 49, 217, 171, 230, 91, 2, 107, 197, 3, 15, 228,
  124, 134, 245, 143, 164, 170, 165, 204, 235, 4, 16, 2, 177, 86, 5, 216, 61, 230, 160, 208, 184, 123, 175, 64,
  203, 70, 178, 177, 129, 47, 27, 116, 223, 157, 119, 239, 206, 198, 46, 211, 19, 64, 18, 69, 175, 41, 141, 61,
  138, 222, 71, 22, 82, 20, 253, 216, 172, 144, 168, 31, 32, 114, 169, 18, 93, 76, 77, 97, 211, 186, 152, 124,
  16, 222, 147, 68, 49, 77, 163, 35, 253, 113, 127, 245, 224, 143, 17, 183, 88, 5, 19, 37, 40, 102, 127, 6,
  73, 118, 33, 210, 19, 149, 236, 66, 3, 176, 33, 217, 133, 232, 30, 229, 179, 176, 118, 77, 236, 215, 100, 233,
  66, 145, 98, 61, 6, 225, 42, 133, 66, 115, 2, 33, 22, 5, 197, 70, 51, 11, 10, 73, 211, 200, 173, 64,
  18, 239, 171, 21, 18, 242, 80, 193, 60, 64, 87, 137, 62, 120, 148, 7, 0, 193, 108, 233, 73, 38, 113, 66,
  232, 203, 115, 78, 131, 222, 215, 29, 22, 243, 130, 165, 187, 60, 144, 115, 199, 114, 217, 145, 44, 166, 199, 23,
  170, 195, 17, 51, 170, 38, 73, 254, 221, 171, 222, 147, 116, 111, 209, 196, 253, 213, 202, 102, 29, 49, 249, 228,
  14, 15, 204, 16, 87, 15, 39, 254, 249, 72, 53, 182, 169, 147, 242, 42, 180, 158, 157, 134, 81, 6, 21, 7,
  171, 70, 178, 152, 30, 212, 214, 87, 33, 244, 141, 14, 169, 66, 88, 15, 220, 72, 210, 77, 236, 201, 56, 36,
  139, 114, 145, 241, 128, 19, 52, 249, 228, 14, 216, 13, 79, 22, 56, 19, 97, 76, 168, 28, 228, 181, 191, 220,
  98, 57, 56, 5, 43, 151, 108, 24, 33, 217, 253, 144, 13, 194, 177, 10, 40, 87, 13, 96, 154, 161, 56, 49,
  9, 177, 88, 97, 7, 227, 46, 121, 140, 230, 142, 93, 80, 186, 177, 95, 178, 228, 43, 29, 59, 152, 224, 36,
  219, 160, 84, 84, 250, 15, 9, 121, 148, 29, 209, 139, 116, 160, 11, 238, 25, 248, 104, 119, 65, 73, 99, 173,
  240, 2, 139, 194, 38, 36, 188, 125, 242, 79, 135, 125, 199, 233, 46, 64, 103, 103, 211, 155, 68, 236, 102, 77,
  80, 134, 55, 129, 2, 255, 51, 242, 102, 233, 181, 151, 107, 86, 86, 249, 29, 70, 83, 19, 92, 60, 27, 210,
  214, 56, 77, 122, 79, 221, 166, 35, 28, 162, 135, 100, 219, 12, 229, 81, 233, 130, 131, 114, 112, 208, 5, 231,
  223, 197, 205, 4, 151, 13, 31, 104, 13, 15, 64, 144, 77, 6, 160, 212, 15, 74, 47, 213, 17, 255, 113, 35,
  187, 121, 141, 92, 3, 116, 243, 242, 219, 193, 163, 184, 5, 69, 237, 222, 92, 29, 17, 121, 195, 41, 171, 19,
  23, 66, 72, 247, 56, 7, 51, 35, 19, 154, 100, 24, 85, 8, 52, 69, 54, 171, 190, 119, 51, 208, 8, 54,
  101, 35, 144, 143, 216, 8, 71, 112, 15, 237, 27, 110, 79, 19, 212, 210, 4, 247, 115, 215, 63, 251, 204, 106,
  123, 119, 150, 234, 80, 156, 12, 231, 93, 139, 20, 16, 150, 179, 166, 10, 216, 118, 101, 163, 105, 235, 168, 162,
  192, 101, 176, 57, 88, 119, 179, 218, 127, 225, 240, 250, 72, 124, 54, 83, 248, 81, 116, 217, 112, 10, 84, 23,
  7, 22, 12, 217, 201, 9, 106, 142, 187, 147, 17, 49, 239, 100, 125, 242, 212, 83, 169, 160, 197, 195, 248, 63,
  26, 158, 128, 241, 33, 62, 92, 31, 169, 107, 95, 24, 113, 112, 5, 175, 112, 125, 249, 209, 70, 20, 48, 55,
  240, 244, 118, 105, 181, 251, 44, 156, 101, 23, 202, 91, 245, 234, 230, 50, 104, 62, 88, 66, 3, 76, 244, 199,
  21, 182, 224, 21, 66, 32, 15, 237, 48, 71, 154, 44, 85, 238, 192, 242, 225, 176, 171, 122, 188, 78, 104, 148,
  123, 89, 2, 192, 238, 236, 140, 30, 208, 73, 163, 252, 182, 147, 229, 33, 194, 229, 44, 171, 156, 39, 186, 120,
  86, 185, 7, 116, 162, 172, 114, 15, 55, 30, 18, 188, 27, 206, 190, 82, 199, 89, 32, 73, 190, 84, 160, 192,
  193, 40, 144, 106, 126, 135, 140, 221, 155, 141, 0, 143, 80, 180, 26, 225, 202, 173, 106, 181, 189, 143, 154, 85,
  18, 70, 125, 22, 67, 207, 4, 75, 144, 101, 234, 1, 21, 158, 158, 32, 12, 252, 191, 31, 104, 25, 161, 17,
  99, 104, 79, 13, 115, 226, 42, 50, 16, 9, 6, 6, 97, 58, 9, 231, 78, 226, 232, 13, 138, 205, 196, 29,
  199, 0, 201, 75, 10, 29, 1, 190, 87, 191, 213, 75, 96, 164, 209, 44, 170, 165, 40, 5, 230, 180, 60, 194,
  1, 23, 189, 136, 150, 244, 118, 149, 92, 44, 137, 205, 102, 97, 106, 18, 16, 184, 40, 243, 65, 32, 105, 36,
  35, 206, 9, 193, 90, 210, 46, 241, 196, 246, 255, 126, 154, 160, 33, 202, 131, 0, 10, 179, 106, 111, 5, 3,
  102, 250, 243, 42, 225, 4, 110, 233, 230, 72, 73, 94, 139, 2, 154, 143, 64, 18, 90, 208, 84, 73, 64, 110,
  0, 37, 31, 131, 22, 140, 173, 44, 99, 44, 125, 64, 186, 205, 219, 99, 167, 95, 105, 132, 37, 141, 25, 96,
  61, 203, 183, 216, 52, 185, 91, 177, 248, 89, 38, 36, 28, 165, 90, 14, 167, 80, 121, 11, 133, 45, 220, 6,
  249, 189, 51, 206, 162, 39, 88, 205, 52, 194, 146, 76, 244, 98, 244, 149, 71, 75, 167, 109, 149, 174, 61, 106,
  0, 9, 76, 186, 190, 20, 14, 136, 116, 63, 155, 238, 71, 112, 75, 253, 191, 222, 14, 41, 59, 29, 44, 127,
  10, 103, 45, 84, 111, 2, 147, 44, 28, 194, 18, 117, 87, 56, 117, 45, 233, 46, 243, 130, 29, 16, 171, 193,
  160, 67, 28, 86, 37, 168, 228, 57, 119, 135, 206, 151, 145, 16, 91, 36, 194, 134, 34, 130, 165, 141, 167, 71,
  4, 107, 3, 47, 2, 9, 70, 43, 161, 140, 4, 232, 14, 153, 206, 3, 150, 38, 1, 61, 162, 36, 16, 165,
  221, 175, 173, 81, 166, 209, 64, 126, 128, 216, 168, 43, 93, 32, 177, 242, 52, 162, 44, 193, 25, 68, 61, 25,
  143, 197, 70, 71, 46, 242, 8, 200, 48, 3, 82, 112, 148, 162, 238, 47, 228, 183, 98, 249, 90, 45, 71, 48,
  47, 79, 117, 211, 194, 76, 95, 232, 103, 56, 50, 84, 30, 60, 53, 65, 83, 85, 41, 18, 20, 165, 144, 34,
  130, 14, 73, 19, 215, 250, 203, 9, 94, 173, 138, 36, 216, 196, 173, 103, 25, 61, 128, 91, 181, 14, 180, 141,
  248, 120, 249, 230, 177, 112, 201, 18, 28, 193, 10, 96, 202, 43, 130, 181, 226, 138, 93, 158, 50, 66, 119, 88,
  72, 172, 158, 176, 52, 76, 104, 198, 97, 242, 182, 44, 44, 187, 228, 109, 205, 182, 151, 116, 15, 198, 67, 168,
  47, 63, 5, 17, 143, 84, 22, 170, 72, 25, 44, 28, 38, 232, 121, 123, 24, 92, 22, 246, 243, 137, 110, 160,
  60, 157, 29, 93, 21, 185, 149, 81, 187, 146, 37, 114, 121, 77, 132, 97, 221, 246, 136, 15, 131, 99, 78, 103,
  19, 38, 15, 139, 84, 216, 34, 28, 104, 244, 177, 67, 215, 252, 72, 232, 154, 238, 141, 234, 164, 229, 93, 89,
  154, 112, 195, 178, 82, 15, 220, 158, 86, 143, 51, 155, 0, 174, 232, 14, 75, 37, 201, 214, 157, 193, 198, 38,
  190, 235, 142, 207, 0, 124, 215, 93, 130, 2, 210, 238, 2, 223, 90, 72, 20, 229, 24, 47, 24, 236, 202, 79,
  177, 200, 180, 135, 205, 7, 132, 117, 14, 35, 151, 27, 31, 50, 17, 254, 46, 239, 54, 60, 28, 71, 132, 114,
  77, 55, 81, 80, 236, 251, 138, 116, 238, 69, 170, 156, 233, 174, 93, 132, 113, 202, 247, 40, 170, 246, 150, 185,
  204, 98, 39, 13, 235, 21, 136, 181, 52, 81, 30, 211, 172, 68, 180, 220, 251, 5, 130, 158, 151, 201, 159, 195,
  157, 137, 236, 83, 62, 131, 248, 217, 84, 49, 202, 107, 179, 235, 139, 83, 133, 88, 132, 99, 140, 12, 123, 233,
  2, 37, 68, 210, 215, 237, 65, 190, 28, 63, 139, 56, 75, 145, 95, 22, 241, 89, 153, 200, 42, 168, 97, 14,
  97, 21, 221, 131, 253, 4, 154, 194, 246, 5, 87, 25, 135, 237, 179, 27, 169, 13, 87, 163, 59, 2, 16, 230,
  73, 183, 103, 181, 162, 28, 193, 54, 214, 106, 120, 6, 3, 58, 182, 240, 44, 92, 17, 141, 93, 85, 175, 223,
  194, 171, 47, 139, 160, 143, 82, 116, 99, 4, 157, 103, 13, 231, 126, 129, 63, 31, 206, 189, 164, 28, 49, 108,
  165, 55, 194, 153, 68, 87, 40, 46, 132, 198, 172, 195, 7, 216, 25, 20, 221, 246, 81, 75, 187, 187, 79, 227,
  26, 178, 119, 159, 6, 205, 18, 202, 150, 252, 131, 16, 47, 97, 61, 104, 166, 8, 218, 232, 39, 106, 235, 57,
  201, 16, 105, 84, 180, 101, 78, 161, 71, 146, 123, 48, 7, 45, 32, 114, 137, 96, 208, 112, 85, 77, 116, 159,
  210, 15, 107, 180, 142, 137, 56, 142, 170, 60, 209, 12, 219, 65, 34, 91, 200, 32, 132, 196, 15, 66, 112, 190,
  57, 137, 223, 13, 81, 198, 59, 48, 15, 51, 22, 241, 73, 162, 72, 201, 84, 133, 36, 207, 71, 237, 177, 244,
  65, 32, 246, 154, 139, 187, 199, 163, 13, 121, 98, 41, 203, 202, 43, 43, 111, 115, 180, 1, 55, 156, 57, 231,
  47, 0, 36, 221, 49, 241, 93, 91, 148, 146, 74, 107, 150, 252, 214, 226, 178, 133, 65, 130, 217, 197, 199, 43,
  1, 148, 68, 8, 66, 6, 35, 217, 164, 255, 219, 72, 151, 93, 9, 110, 215, 236, 45, 213, 165, 17, 85, 217,
  39, 108, 241, 38, 186, 49, 116, 78, 135, 100, 93, 189, 112, 47, 206, 222, 34, 195, 241, 38, 209, 69, 154, 181,
  180, 40, 75, 23, 30, 101, 245, 196, 19, 150, 182, 96, 111, 18, 44, 92, 14, 83, 152, 106, 101, 157, 164, 70,
  178, 7, 227, 85, 65, 86, 15, 146, 209, 176, 138, 30, 180, 23, 175, 64, 178, 125, 236, 126, 128, 151, 121, 246,
  205, 36, 10, 142, 133, 141, 85, 44, 148, 134, 208, 3, 121, 36, 211, 199, 30, 194, 88, 145, 62, 116, 151, 94,
  0, 193, 10, 127, 53, 226, 129, 21, 46, 100, 57, 81, 29, 3, 112, 97, 192, 7, 217, 230, 107, 189, 239, 236,
  43, 6, 44, 18, 105, 30, 218, 97, 139, 48, 255, 246, 108, 211, 40, 14, 85, 204, 164, 67, 26, 22, 22, 12,
  145, 136, 198, 224, 170, 18, 162, 51, 185, 153, 32, 124, 36, 11, 107, 103, 151, 64, 246, 119, 12, 229, 231, 106,
  108, 117, 157, 122, 18, 221, 84, 2, 27, 95, 186, 9, 103, 113, 58, 145, 132, 75, 26, 76, 132, 207, 242, 22,
  10, 216, 119, 124, 1, 86, 4, 5, 85, 110, 87, 186, 202, 136, 116, 202, 57, 86, 118, 165, 224, 124, 99, 253,
  68, 31, 64, 224, 67, 71, 56, 108, 52, 243, 55, 114, 52, 140, 52, 179, 3, 176, 178, 93, 178, 90, 130, 242,
  112, 95, 235, 151, 213, 248, 254, 172, 116, 119, 182, 246, 85, 161, 112, 214, 156, 111, 252, 225, 20, 187, 8, 188,
  74, 64, 172, 232, 47, 12, 193, 52, 173, 6, 46, 235, 78, 23, 152, 177, 26, 54, 15, 131, 146, 183, 251, 166,
  172, 82, 67, 9, 71, 131, 25, 160, 36, 148, 6, 51, 182, 50, 77, 75, 231, 157, 38, 186, 179, 61, 149, 129,
  117, 179, 206, 142, 143, 52, 33, 105, 144, 103, 239, 201, 2, 96, 155, 46, 173, 89, 161, 165, 188, 65, 183, 62,
  152, 178, 166, 46, 249, 157, 185, 120, 221, 142, 184, 156, 206, 74, 88, 26, 250, 41, 27, 46, 237, 242, 100, 49,
  238, 230, 133, 132, 6, 214, 61, 222, 77, 209, 168, 235, 134, 21, 65, 124, 5, 202, 3, 173, 236, 157, 161, 239,
  94, 67, 56, 221, 172, 139, 109, 18, 186, 89, 117, 77, 24, 119, 23, 244, 82, 140, 39, 1, 177, 66, 190, 52,
  196, 210, 116, 198, 41, 188, 27, 0, 56, 35, 88, 120, 128, 245, 78, 66, 19, 16, 43, 53, 131, 162, 172, 114,
  79, 103, 173, 121, 95, 18, 96, 31, 93, 217, 109, 18, 18, 232, 118, 205, 61, 46, 29, 14, 116, 233, 182, 171,
  4, 228, 97, 131, 107, 48, 74, 3, 168, 9, 212, 236, 231, 107, 241, 76, 93, 167, 148, 199, 21, 187, 159, 203,
  166, 45, 145, 144, 52, 140, 140, 222, 101, 105, 136, 41, 132, 73, 219, 60, 50, 183, 172, 27, 128, 49, 197, 18,
  5, 73, 195, 22, 58, 32, 152, 185, 222, 59, 22, 219, 201, 177, 230, 239, 187, 103, 50, 222, 149, 150, 128, 52,
  140, 76, 27, 65, 105, 48, 35, 69, 241, 116, 120, 0, 112, 57, 156, 101, 24, 86, 123, 24, 132, 193, 227, 157,
  18, 14, 171, 51, 201, 71, 172, 197, 9, 232, 238, 174, 21, 72, 226, 214, 150, 179, 208, 243, 181, 44, 35, 254,
  127, 108, 56, 194, 210, 96, 70, 72, 0, 167, 201, 12, 122, 204, 215, 202, 30, 39, 116, 18, 18, 171, 0, 211,
  1, 44, 77, 67, 11, 50, 174, 144, 187, 184, 218, 117, 169, 191, 199, 61, 30, 97, 177, 234, 143, 152, 143, 211,
  212, 47, 184, 250, 107, 143, 153, 181, 188, 9, 238, 11, 221, 182, 159, 97, 45, 131, 217, 69, 89, 126, 104, 150,
  106, 187, 93, 115, 139, 56, 103, 159, 250, 153, 197, 203, 62, 245, 35, 213, 72, 130, 18, 229, 114, 176, 129, 131,
  78, 43, 93, 59, 2, 122, 171, 183, 44, 128, 40, 50, 157, 119, 36, 172, 114, 180, 113, 16, 81, 96, 40, 170,
  176, 225, 192, 12, 181, 21, 103, 130, 89, 84, 167, 52, 66, 210, 208, 143, 239, 133, 161, 48, 1, 223, 14, 192,
  180, 96, 40, 186, 17, 142, 6, 51, 144, 98, 20, 13, 149, 58, 113, 0, 64, 154, 181, 48, 142, 176, 60, 208,
  202, 46, 163, 105, 208, 90, 254, 13, 210, 160, 149, 160, 75, 2, 215, 11, 185, 178, 3, 201, 164, 104, 226, 170,
  17, 144, 6, 51, 245, 109, 40, 13, 49, 175, 54, 96, 112, 217, 167, 105, 140, 160, 56, 143, 164, 131, 194, 108,
  205, 253, 210, 129, 170, 178, 64, 187, 126, 4, 229, 68, 248, 143, 48, 205, 165, 25, 57, 87, 202, 141, 243, 111,
  39, 35, 36, 86, 37, 252, 67, 73, 148, 53, 3, 20, 188, 36, 247, 29, 156, 24, 33, 105, 8, 76, 232, 201,
  42, 99, 27, 1, 20, 21, 236, 137, 59, 5, 9, 170, 92, 178, 65, 120, 18, 149, 208, 66, 245, 44, 137, 103,
  146, 251, 181, 152, 164, 191, 154, 142, 144, 88, 60, 37, 107, 68, 189, 40, 53, 158, 73, 49, 201, 73, 22, 151,
  132, 55, 181, 21, 169, 23, 47, 214, 65, 172, 101, 216, 88, 255, 244, 163, 152, 18, 240, 170, 10, 39, 96, 30,
  54, 148, 87, 162, 88, 241, 65, 192, 66, 105, 232, 134, 99, 112, 68, 98, 213, 223, 161, 27, 164, 233, 26, 203,
  42, 38, 195, 18, 169, 111, 144, 166, 52, 165, 10, 180, 88, 48, 5, 217, 128, 96, 182, 56, 61, 241, 192, 50,
  19, 111, 30, 65, 81, 49, 48, 152, 11, 42, 215, 63, 108, 136, 96, 186, 82, 235, 31, 9, 72, 131, 153, 86,
  39, 142, 6, 52, 176, 201, 8, 133, 149, 132, 162, 0, 10, 187, 17, 159, 213, 128, 88, 153, 21, 90, 197, 176,
  178, 114, 219, 14, 208, 212, 233, 87, 29, 224, 27, 161, 170, 2, 64, 84, 55, 112, 124, 18, 150, 7, 138, 224,
  201, 48, 202, 35, 95, 87, 64, 68, 199, 50, 199, 93, 196, 205, 250, 228, 34, 65, 149, 115, 64, 10, 192, 138,
  101, 100, 0, 149, 181, 245, 17, 20, 197, 145, 33, 77, 169, 252, 9, 146, 194, 23, 106, 10, 32, 42, 231, 130,
  217, 73, 26, 118, 146, 234, 144, 224, 56, 35, 159, 109, 0, 130, 89, 26, 201, 13, 116, 172, 130, 73, 16, 9,
  70, 43, 136, 29, 13, 210, 241, 228, 214, 102, 162, 227, 180, 31, 131, 56, 176, 56, 80, 114, 0, 139, 125, 172,
  177, 151, 48, 193, 104, 85, 222, 29, 126, 209, 246, 80, 209, 205, 27, 43, 236, 184, 11, 174, 72, 116, 121, 55,
  107, 2, 39, 68, 18, 164, 99, 225, 157, 97, 196, 88, 86, 223, 212, 183, 118, 207, 180, 46, 135, 255, 99, 201,
  177, 35, 65, 58, 222, 90, 122, 207, 4, 67, 186, 130, 173, 235, 240, 56, 174, 120, 25, 188, 67, 75, 214, 19,
  164, 227, 128, 73, 134, 192, 88, 98, 32, 154, 167, 86, 106, 137, 216, 101, 45, 197, 232, 245, 207, 90, 70, 13,
  79, 159, 237, 48, 142, 241, 58, 187, 66, 136, 4, 179, 9, 18, 140, 86, 123, 214, 101, 23, 230, 156, 129, 93,
  243, 173, 202, 60, 195, 111, 106, 8, 35, 134, 221, 13, 85, 134, 10, 187, 27, 58, 192, 85, 130, 4, 51, 84,
  74, 7, 248, 69, 87, 137, 250, 54, 239, 101, 6, 183, 238, 241, 190, 218, 125, 217, 227, 85, 183, 4, 74, 136,
  96, 180, 170, 70, 1, 193, 200, 163, 35, 157, 50, 137, 105, 9, 219, 229, 243, 72, 248, 160, 107, 222, 84, 235,
  135, 9, 209, 49, 81, 160, 31, 36, 88, 93, 76, 119, 72, 176, 72, 73, 58, 143, 143, 207, 1, 242, 118, 159,
  182, 83, 49, 238, 62, 29, 204, 80, 94, 66, 116, 44, 188, 243, 19, 24, 203, 42, 186, 250, 118, 253, 211, 128,
  236, 240, 122, 136, 63, 171, 97, 28, 77, 95, 132, 74, 144, 142, 133, 11, 28, 51, 193, 108, 54, 255, 73, 238,
  174, 27, 101, 24, 94, 255, 180, 149, 48, 236, 52, 79, 245, 104, 9, 209, 113, 223, 159, 85, 162, 99, 138, 128,
  245, 83, 134, 203, 117, 195, 186, 62, 181, 9, 34, 118, 207, 152, 90, 237, 42, 33, 58, 238, 187, 217, 139, 4,
  19, 179, 157, 226, 154, 65, 96, 52, 64, 216, 74, 43, 92, 209, 48, 8, 131, 199, 163, 40, 64, 176, 116, 88,
  244, 136, 96, 111, 41, 118, 3, 1, 227, 147, 43, 235, 202, 54, 245, 163, 218, 85, 126, 9, 246, 183, 171, 252,
  140, 68, 88, 23, 18, 114, 149, 227, 238, 75, 247, 57, 108, 37, 68, 199, 215, 74, 239, 136, 177, 180, 226, 139,
  46, 55, 87, 69, 203, 15, 195, 51, 85, 122, 28, 102, 87, 93, 70, 16, 7, 8, 102, 40, 137, 52, 210, 177,
  240, 198, 7, 162, 99, 218, 229, 189, 209, 95, 80, 246, 249, 194, 198, 174, 223, 28, 119, 111, 66, 161, 19, 200,
  246, 142, 65, 148, 172, 165, 30, 67, 181, 145, 132, 9, 230, 211, 143, 225, 114, 141, 175, 183, 143, 106, 196, 94,
  150, 118, 209, 10, 84, 216, 97, 39, 144, 96, 117, 153, 28, 3, 17, 166, 37, 58, 170, 230, 206, 52, 27, 52,
  2, 4, 139, 8, 141, 29, 134, 176, 29, 60, 12, 197, 164, 157, 37, 94, 18, 30, 152, 157, 36, 89, 36, 48,
  76, 110, 219, 33, 91, 217, 30, 181, 243, 192, 220, 21, 62, 38, 225, 129, 57, 48, 95, 192, 2, 35, 181, 8,
  10, 178, 213, 220, 68, 10, 206, 193, 99, 73, 50, 26, 32, 24, 173, 132, 242, 180, 42, 86, 84, 8, 49, 83,
  13, 248, 222, 3, 124, 159, 209, 41, 29, 33, 130, 93, 254, 155, 8, 4, 75, 122, 0, 15, 230, 97, 93, 251,
  61, 9, 49, 86, 18, 254, 69, 160, 203, 68, 60, 22, 152, 181, 195, 1, 193, 113, 247, 70, 18, 107, 72, 16,
  193, 84, 26, 197, 37, 198, 218, 250, 86, 68, 66, 4, 163, 90, 68, 7, 229, 195, 160, 192, 44, 16, 76, 29,
  40, 39, 36, 152, 178, 107, 92, 36, 200, 42, 179, 53, 253, 121, 46, 69, 129, 4, 66, 188, 49, 121, 158, 161,
  253, 4, 215, 41, 67, 66, 172, 146, 230, 206, 28, 87, 165, 151, 166, 12, 73, 225, 228, 165, 37, 210, 139, 128,
  93, 199, 36, 64, 199, 77, 127, 55, 104, 62, 116, 27, 82, 81, 252, 119, 195, 56, 65, 13, 66, 140, 70, 50,
  2, 4, 195, 182, 164, 149, 180, 85, 219, 210, 47, 43, 143, 148, 168, 65, 18, 156, 143, 128, 191, 38, 48, 132,
  2, 219, 72, 49, 245, 218, 189, 70, 18, 124, 235, 113, 120, 27, 33, 130, 109, 197, 194, 3, 172, 220, 106, 148,
  155, 86, 51, 122, 15, 11, 9, 177, 138, 21, 246, 115, 90, 57, 205, 204, 1, 164, 114, 79, 137, 128, 56, 26,
  2, 151, 170, 140, 16, 193, 108, 97, 212, 32, 58, 190, 86, 106, 75, 116, 140, 166, 181, 211, 4, 232, 120, 107,
  105, 61, 12, 12, 134, 0, 22, 192, 86, 10, 2, 150, 44, 206, 88, 127, 140, 129, 83, 109, 176, 22, 128, 190,
  192, 141, 122, 38, 33, 86, 89, 254, 34, 3, 43, 215, 191, 224, 136, 162, 169, 187, 164, 12, 192, 116, 88, 200,
  139, 17, 162, 227, 3, 73, 34, 64, 176, 209, 245, 214, 88, 21, 11, 155, 201, 215, 0, 113, 246, 229, 51, 167,
  45, 199, 24, 17, 200, 185, 19, 56, 74, 148, 32, 185, 187, 28, 221, 200, 70, 54, 140, 19, 18, 162, 99, 205,
  111, 184, 60, 199, 169, 153, 186, 104, 177, 96, 121, 253, 13, 127, 29, 182, 193, 35, 225, 149, 75, 180, 218, 71,
  43, 7, 33, 59, 16, 229, 97, 3, 66, 27, 233, 174, 154, 210, 13, 18, 160, 227, 255, 128, 230, 68, 199, 143,
  240, 206, 144, 142, 73, 189, 153, 19, 193, 124, 153, 55, 31, 225, 40, 4, 196, 233, 130, 73, 16, 83, 188, 15,
  112, 111, 58, 216, 119, 9, 76, 147, 0, 170, 141, 98, 195, 79, 102, 3, 89, 66, 113, 39, 217, 179, 89, 229,
  15, 221, 101, 179, 210, 139, 32, 40, 161, 41, 132, 91, 206, 191, 243, 173, 75, 138, 53, 235, 12, 50, 123, 109,
  247, 13, 109, 96, 230, 176, 106, 17, 42, 126, 20, 48, 77, 88, 229, 237, 173, 132, 72, 205, 178, 148, 103, 123,
  122, 0, 43, 207, 166, 23, 64, 88, 2, 176, 185, 216, 163, 145, 167, 137, 129, 68, 142, 53, 11, 63, 180, 171,
  176, 37, 109, 3, 59, 97, 30, 92, 163, 87, 77, 96, 154, 22, 156, 200, 89, 249, 180, 68, 48, 206, 54, 163,
  240, 194, 155, 109, 6, 220, 129, 37, 27, 15, 120, 100, 87, 246, 120, 217, 2, 47, 19, 26, 11, 71, 172, 2,
  195, 136, 184, 230, 203, 178, 132, 172, 59, 125, 119, 9, 221, 232, 36, 237, 130, 203, 98, 75, 212, 149, 37, 33,
  111, 132, 4, 166, 48, 38, 69, 193, 209, 97, 215, 245, 129, 48, 200, 117, 81, 71, 225, 188, 237, 132, 8, 77,
  110, 181, 210, 199, 174, 147, 216, 70, 255, 229, 134, 84, 141, 94, 246, 70, 240, 200, 94, 53, 53, 251, 180, 109,
  91, 73, 56, 208, 88, 11, 21, 19, 156, 57, 172, 56, 78, 187, 205, 97, 84, 54, 179, 222, 87, 204, 215, 135,
  45, 138, 37, 196, 47, 91, 252, 144, 108, 23, 254, 204, 97, 85, 92, 2, 39, 4, 110, 60, 123, 247, 81, 204,
  121, 117, 18, 36, 195, 26, 243, 129, 217, 51, 68, 168, 107, 178, 103, 16, 33, 181, 100, 207, 96, 149, 193, 161,
  192, 105, 234, 151, 117, 255, 204, 67, 84, 3, 55, 12, 2, 151, 187, 97, 152, 135, 104, 61, 79, 10, 154, 38,
  94, 12, 111, 205, 10, 187, 166, 15, 186, 60, 118, 106, 126, 135, 121, 204, 122, 174, 33, 193, 125, 217, 0, 58,
  76, 107, 220, 159, 18, 108, 219, 166, 237, 53, 66, 24, 68, 130, 26, 129, 18, 26, 103, 251, 229, 207, 180, 226,
  236, 65, 107, 119, 143, 75, 167, 173, 118, 33, 179, 113, 109, 239, 194, 43, 171, 240, 45, 65, 155, 10, 209, 215,
  28, 89, 11, 108, 201, 247, 4, 204, 230, 102, 157, 166, 235, 83, 63, 104, 171, 217, 167, 138, 36, 84, 36, 64,
  76, 114, 131, 199, 19, 28, 146, 239, 116, 32, 1, 116, 233, 62, 69, 12, 34, 113, 81, 158, 12, 7, 6, 141,
  253, 40, 18, 204, 80, 225, 198, 34, 136, 38, 251, 81, 111, 7, 77, 64, 91, 246, 7, 93, 94, 180, 220, 1,
  214, 246, 141, 168, 1, 40, 164, 176, 231, 61, 2, 241, 239, 195, 1, 30, 224, 159, 88, 235, 28, 192, 127, 64,
  238, 52, 18, 20, 155, 208, 147, 68, 168, 236, 155, 181, 173, 64, 26, 8, 12, 153, 114, 52, 160, 106, 28, 29,
  193, 220, 16, 177, 132, 138, 8, 214, 95, 209, 16, 224, 255, 128, 25, 167, 4, 207, 183, 189, 58, 102, 164, 105,
  194, 232, 101, 36, 168, 194, 181, 222, 232, 129, 16, 162, 250, 31, 115, 20, 2, 27, 76, 192, 113, 30, 11, 57,
  63, 1, 210, 164, 13, 61, 1, 177, 230, 64, 21, 34, 142, 108, 97, 220, 140, 17, 138, 185, 166, 74, 2, 40,
  155, 166, 206, 91, 159, 156, 0, 90, 58, 73, 208, 86, 130, 159, 62, 247, 37, 230, 211, 117, 62, 130, 112, 152,
  39, 153, 20, 132, 152, 159, 187, 209, 20, 147, 244, 87, 55, 18, 148, 57, 223, 56, 101, 140, 60, 67, 231, 5,
  0, 170, 24, 195, 79, 1, 36, 75, 47, 170, 146, 96, 125, 216, 217, 127, 134, 59, 248, 212, 12, 64, 130, 164,
  41, 110, 71, 56, 233, 238, 114, 25, 209, 17, 156, 131, 136, 163, 59, 68, 48, 181, 7, 230, 136, 96, 38, 139,
  167, 145, 128, 52, 245, 187, 29, 195, 56, 112, 77, 66, 9, 41, 7, 193, 151, 20, 32, 138, 25, 154, 38, 9,
  68, 85, 178, 170, 63, 130, 105, 6, 55, 145, 0, 90, 164, 66, 230, 0, 209, 249, 136, 7, 74, 248, 204, 162,
  177, 37, 213, 153, 20, 85, 10, 50, 130, 50, 115, 62, 183, 244, 134, 137, 198, 3, 91, 18, 83, 212, 217, 168,
  17, 142, 42, 218, 8, 92, 179, 31, 185, 113, 89, 140, 9, 107, 100, 52, 144, 144, 108, 46, 71, 248, 35, 105,
  226, 89, 219, 77, 210, 96, 70, 198, 128, 228, 161, 140, 80, 220, 4, 78, 97, 99, 86, 20, 226, 84, 27, 23,
  210, 72, 48, 125, 133, 139, 70, 72, 26, 250, 54, 6, 177, 88, 245, 219, 225, 7, 176, 162, 223, 23, 89, 2,
  171, 96, 211, 241, 135, 152, 5, 198, 219, 22, 7, 188, 248, 205, 56, 28, 90, 171, 34, 235, 83, 180, 244, 129,
  225, 40, 88, 17, 23, 29, 10, 103, 237, 106, 115, 186, 239, 218, 237, 22, 189, 211, 53, 69, 8, 25, 172, 166,
  132, 156, 50, 173, 58, 101, 95, 175, 192, 152, 192, 219, 224, 198, 200, 8, 42, 64, 49, 162, 72, 101, 14, 230,
  166, 150, 144, 126, 230, 33, 222, 141, 82, 29, 138, 237, 22, 174, 47, 176, 213, 53, 92, 191, 204, 183, 103, 24,
  79, 72, 21, 82, 10, 88, 2, 1, 242, 2, 89, 23, 8, 7, 196, 187, 11, 44, 94, 111, 117, 143, 107, 154,
  119, 75, 97, 221, 176, 17, 226, 82, 205, 82, 177, 163, 190, 59, 225, 208, 78, 101, 22, 252, 61, 10, 246, 44,
  51, 160, 3, 144, 89, 240, 158, 24, 14, 178, 199, 153, 49, 96, 100, 143, 127, 168, 171, 173, 114, 228, 132, 144,
  77, 129, 146, 60, 135, 255, 241, 27, 128, 107, 67, 80, 218, 110, 165, 33, 174, 114, 196, 166, 222, 33, 40, 52,
  155, 194, 171, 180, 166, 14, 221, 129, 178, 119, 43, 108, 84, 9, 233, 118, 214, 154, 108, 223, 141, 129, 252, 181,
  181, 219, 222, 106, 171, 97, 182, 189, 230, 231, 144, 108, 123, 31, 178, 206, 36, 44, 77, 16, 86, 90, 171, 1,
  24, 151, 237, 119, 227, 6, 228, 222, 239, 78, 14, 152, 188, 43, 193, 242, 109, 59, 23, 160, 203, 7, 68, 46,
  126, 5, 231, 110, 200, 16, 114, 232, 122, 181, 80, 228, 225, 201, 91, 211, 60, 187, 22, 12, 214, 221, 119, 127,
  16, 43, 16, 48, 33, 249, 6, 42, 159, 112, 205, 27, 122, 192, 41, 155, 215, 189, 140, 113, 119, 66, 54, 57,
  184, 238, 179, 184, 199, 106, 89, 196, 248, 112, 129, 70, 80, 154, 30, 148, 159, 3, 253, 202, 7, 101, 10, 243,
  23, 32, 180, 49, 130, 210, 116, 198, 9, 147, 214, 165, 84, 57, 107, 23, 50, 27, 215, 15, 9, 88, 196, 177,
  104, 236, 93, 120, 193, 185, 60, 39, 104, 190, 109, 192, 11, 101, 177, 249, 192, 86, 207, 118, 29, 220, 153, 63,
  194, 242, 221, 127, 227, 148, 98, 87, 224, 241, 49, 32, 79, 247, 83, 62, 18, 88, 213, 125, 114, 110, 160, 38,
  88, 240, 153, 80, 45, 158, 75, 80, 34, 193, 68, 201, 193, 39, 33, 41, 188, 134, 118, 78, 168, 215, 150, 132,
  3, 224, 223, 215, 28, 29, 75, 211, 243, 173, 239, 17, 78, 130, 152, 26, 108, 4, 187, 60, 75, 213, 8, 162,
  136, 85, 69, 72, 160, 52, 149, 140, 22, 35, 177, 209, 124, 109, 74, 130, 202, 80, 127, 246, 138, 34, 1, 114,
  46, 34, 96, 82, 79, 224, 52, 192, 141, 103, 117, 228, 35, 44, 250, 64, 163, 191, 96, 244, 107, 89, 237, 227,
  240, 19, 210, 112, 152, 128, 41, 20, 85, 87, 132, 35, 97, 167, 45, 3, 9, 70, 76, 185, 208, 8, 77, 30,
  142, 220, 22, 150, 188, 254, 134, 207, 20, 38, 144, 177, 102, 70, 56, 190, 199, 46, 159, 113, 52, 53, 157, 93,
  24, 158, 100, 230, 111, 63, 2, 83, 74, 158, 225, 3, 52, 98, 72, 22, 233, 213, 79, 183, 60, 210, 17, 146,
  233, 233, 172, 246, 35, 135, 63, 159, 104, 105, 35, 91, 199, 11, 214, 160, 224, 166, 113, 231, 71, 61, 6, 171,
  201, 78, 144, 224, 105, 112, 20, 224, 159, 231, 254, 63, 64, 84, 153, 254, 116, 26, 78, 54, 13, 235, 132, 184,
  226, 215, 135, 120, 121, 230, 116, 201, 219, 17, 235, 17, 37, 196, 159, 64, 41, 108, 234, 59, 78, 98, 69, 222,
  117, 142, 164, 33, 160, 132, 17, 9, 76, 211, 28, 74, 1, 92, 11, 225, 36, 0, 192, 42, 54, 84, 223, 136,
  142, 3, 254, 78, 145, 144, 76, 251, 16, 230, 196, 160, 115, 94, 234, 0, 240, 79, 198, 189, 153, 230, 160, 13,
  66, 24, 9, 69, 147, 38, 208, 92, 198, 221, 208, 78, 229, 0, 0, 27, 138, 138, 72, 63, 175, 58, 130, 73,
  160, 238, 158, 73, 75, 0, 221, 101, 15, 107, 88, 195, 186, 51, 227, 181, 143, 116, 167, 32, 252, 51, 101, 193,
  207, 231, 124, 132, 82, 156, 164, 129, 176, 216, 56, 73, 29, 70, 88, 110, 167, 71, 171, 144, 206, 170, 111, 42,
  7, 113, 149, 24, 28, 79, 130, 186, 123, 38, 205, 136, 164, 112, 178, 170, 14, 73, 131, 153, 122, 113, 146, 6,
  29, 81, 20, 36, 48, 133, 49, 213, 46, 120, 83, 53, 147, 104, 1, 171, 0, 5, 46, 0, 130, 249, 146, 194,
  70, 195, 98, 37, 250, 132, 137, 68, 20, 6, 186, 26, 168, 169, 88, 136, 35, 192, 112, 120, 129, 51, 19, 214,
  110, 159, 150, 150, 195, 245, 229, 71, 219, 135, 65, 173, 234, 145, 49, 57, 6, 195, 114, 61, 84, 206, 75, 251,
  135, 52, 60, 192, 122, 23, 97, 88, 39, 174, 186, 243, 174, 206, 55, 42, 176, 93, 29, 184, 72, 77, 38, 154,
  82, 7, 71, 214, 135, 235, 123, 154, 173, 42, 215, 127, 108, 31, 66, 241, 90, 139, 179, 74, 190, 10, 169, 106,
  253, 125, 55, 132, 136, 220, 243, 110, 136, 73, 221, 194, 38, 186, 122, 214, 94, 78, 179, 121, 225, 213, 202, 135,
  243, 242, 147, 153, 15, 47, 88, 123, 145, 30, 214, 129, 107, 203, 43, 156, 34, 104, 20, 63, 133, 212, 146, 106,
  186, 157, 110, 253, 32, 10, 14, 221, 20, 34, 28, 238, 186, 199, 135, 90, 54, 76, 192, 26, 11, 60, 38, 12,
  35, 47, 64, 193, 214, 69, 30, 17, 194, 177, 130, 69, 235, 12, 96, 100, 112, 41, 174, 87, 151, 110, 132, 254,
  202, 47, 225, 246, 240, 162, 94, 195, 185, 155, 202, 159, 87, 20, 205, 70, 119, 24, 237, 102, 120, 31, 113, 208,
  229, 66, 116, 22, 63, 171, 87, 160, 164, 113, 54, 154, 232, 174, 122, 9, 103, 158, 51, 232, 71, 93, 46, 8,
  164, 54, 38, 154, 159, 93, 83, 173, 118, 45, 156, 169, 103, 204, 210, 62, 131, 108, 76, 129, 243, 205, 19, 240,
  44, 12, 194, 32, 54, 66, 248, 165, 69, 73, 212, 112, 3, 15, 192, 215, 38, 172, 168, 30, 164, 162, 175, 24,
  234, 181, 103, 117, 3, 250, 246, 1, 236, 6, 228, 121, 24, 21, 134, 84, 118, 122, 57, 252, 50, 174, 124, 173,
  68, 53, 252, 66, 64, 131, 112, 253, 160, 203, 6, 36, 182, 181, 49, 18, 240, 133, 245, 172, 5, 144, 106, 253,
  12, 5, 170, 14, 235, 97, 44, 170, 46, 17, 205, 163, 9, 176, 169, 235, 55, 165, 173, 255, 196, 143, 150, 182,
  200, 240, 107, 49, 52, 55, 231, 225, 64, 60, 203, 217, 36, 64, 121, 68, 81, 68, 17, 210, 189, 249, 57, 38,
  129, 109, 22, 205, 109, 199, 144, 124, 1, 188, 137, 198, 249, 98, 84, 44, 19, 12, 131, 185, 74, 9, 88, 121,
  216, 240, 232, 12, 255, 23, 156, 108, 37, 104, 162, 44, 72, 201, 161, 242, 56, 45, 237, 155, 224, 40, 36, 58,
  161, 72, 97, 131, 85, 229, 8, 162, 97, 50, 1, 226, 8, 76, 42, 251, 46, 80, 138, 100, 224, 23, 66, 0,
  165, 196, 192, 223, 36, 88, 26, 116, 200, 161, 224, 156, 104, 202, 237, 154, 176, 249, 23, 21, 153, 77, 218, 172,
  122, 124, 135, 183, 21, 32, 131, 177, 4, 141, 114, 144, 78, 124, 132, 27, 52, 218, 87, 18, 172, 94, 139, 112,
  76, 134, 130, 114, 184, 95, 75, 192, 164, 46, 46, 83, 41, 186, 242, 175, 217, 45, 65, 171, 185, 47, 16, 50,
  249, 104, 112, 219, 222, 4, 134, 86, 97, 177, 125, 128, 195, 110, 42, 47, 0, 135, 196, 126, 130, 37, 140, 38,
  217, 243, 121, 102, 69, 191, 119, 58, 159, 160, 177, 18, 229, 132, 9, 243, 160, 238, 5, 145, 197, 202, 62, 112,
  11, 9, 49, 214, 211, 36, 89, 34, 152, 128, 45, 118, 68, 48, 119, 165, 12, 137, 142, 175, 205, 89, 78, 192,
  214, 86, 2, 119, 98, 72, 22, 49, 171, 66, 115, 80, 134, 24, 76, 130, 68, 75, 56, 65, 56, 67, 149, 107,
  12, 35, 18, 146, 168, 161, 157, 70, 36, 13, 218, 208, 20, 65, 108, 134, 214, 39, 131, 52, 156, 194, 161, 28,
  65, 121, 203, 92, 164, 207, 162, 21, 16, 235, 248, 232, 170, 14, 46, 136, 132, 111, 237, 5, 205, 236, 40, 67,
  92, 242, 76, 19, 48, 77, 65, 19, 95, 80, 26, 114, 115, 22, 129, 52, 96, 141, 16, 154, 136, 86, 247, 237,
  16, 192, 20, 220, 43, 203, 17, 41, 216, 32, 163, 23, 69, 118, 21, 153, 89, 149, 110, 64, 29, 207, 140, 221,
  16, 147, 114, 100, 186, 228, 251, 122, 200, 151, 100, 189, 10, 31, 34, 234, 226, 17, 241, 34, 223, 77, 17, 84,
  130, 48, 124, 252, 3, 5, 75, 120, 1, 240, 201, 252, 137, 234, 42, 69, 128, 77, 229, 128, 47, 176, 5, 194,
  120, 24, 74, 66, 81, 68, 99, 139, 234, 105, 172, 198, 142, 26, 0, 149, 93, 245, 166, 71, 32, 171, 36, 101,
  212, 160, 73, 119, 21, 243, 9, 195, 48, 213, 100, 18, 44, 221, 98, 30, 109, 66, 186, 146, 139, 70, 166, 119,
  243, 218, 124, 1, 233, 230, 29, 216, 110, 105, 210, 93, 53, 152, 253, 188, 139, 97, 171, 174, 98, 23, 141, 97,
  51, 176, 46, 90, 218, 173, 158, 221, 20, 127, 202, 178, 187, 255, 181, 207, 214, 79, 104, 97, 176, 150, 234, 10,
  131, 16, 224, 180, 19, 206, 27, 134, 11, 161, 162, 26, 155, 216, 178, 91, 119, 123, 12, 98, 188, 176, 253, 23,
  141, 71, 225, 131, 102, 170, 230, 194, 49, 14, 248, 114, 82, 100, 223, 17, 155, 124, 8, 243, 16, 237, 16, 220,
  101, 71, 32, 67, 166, 27, 119, 228, 97, 224, 68, 117, 149, 64, 65, 190, 46, 15, 209, 21, 19, 93, 118, 147,
  136, 6, 41, 170, 11, 165, 227, 230, 118, 107, 124, 128, 144, 239, 54, 183, 97, 147, 222, 157, 140, 122, 176, 160,
  162, 171, 110, 134, 112, 72, 249, 29, 216, 30, 216, 116, 8, 64, 198, 163, 233, 250, 87, 129, 163, 202, 245, 175,
  170, 32, 72, 132, 181, 62, 235, 154, 235, 90, 18, 173, 212, 37, 81, 93, 184, 77, 229, 40, 203, 3, 56, 32,
  255, 73, 117, 149, 167, 50, 150, 174, 158, 50, 17, 82, 93, 43, 86, 85, 186, 179, 216, 102, 29, 219, 103, 169,
  71, 209, 204, 206, 178, 163, 215, 102, 82, 5, 106, 125, 218, 97, 162, 75, 213, 135, 249, 126, 55, 120, 16, 4,
  108, 173, 158, 15, 175, 202, 21, 85, 251, 63, 128, 226, 179, 176, 126, 222, 248, 100, 97, 137, 150, 16, 205, 70,
  192, 26, 113, 93, 109, 191, 25, 62, 150, 162, 123, 102, 86, 121, 88, 153, 29, 155, 89, 243, 240, 132, 155, 163,
  68, 225, 20, 187, 114, 72, 41, 196, 9, 249, 228, 219, 165, 185, 32, 82, 249, 43, 95, 177, 35, 153, 90, 94,
  0, 137, 116, 162, 164, 154, 16, 239, 236, 91, 120, 61, 196, 217, 171, 174, 169, 120, 82, 158, 221, 136, 148, 151,
  141, 186, 146, 15, 17, 31, 76, 100, 125, 166, 34, 218, 235, 162, 31, 137, 13, 219, 229, 113, 135, 68, 128, 162,
  187, 30, 226, 79, 96, 23, 209, 227, 206, 229, 46, 227, 55, 50, 150, 93, 195, 111, 39, 150, 39, 178, 222, 5,
  170, 204, 119, 3, 152, 18, 238, 202, 218, 53, 21, 15, 86, 17, 78, 168, 113, 190, 177, 188, 94, 144, 140, 78,
  217, 84, 192, 1, 209, 240, 26, 199, 209, 123, 97, 187, 7, 111, 62, 76, 162, 9, 11, 20, 88, 107, 25, 138,
  112, 45, 45, 199, 5, 12, 65, 156, 230, 18, 67, 185, 177, 124, 93, 96, 167, 108, 89, 197, 162, 71, 108, 147,
  234, 153, 192, 171, 44, 217, 245, 6, 199, 83, 187, 56, 154, 253, 110, 117, 163, 77, 134, 15, 239, 226, 104, 246,
  234, 153, 253, 204, 204, 93, 134, 34, 154, 240, 125, 193, 113, 54, 33, 159, 206, 159, 238, 250, 28, 213, 91, 93,
  46, 184, 226, 153, 40, 170, 9, 11, 80, 224, 100, 19, 14, 11, 51, 201, 250, 236, 121, 99, 153, 253, 193, 231,
  182, 220, 164, 59, 121, 43, 160, 84, 247, 115, 140, 14, 166, 110, 94, 62, 165, 136, 221, 9, 168, 27, 13, 195,
  47, 241, 209, 69, 118, 235, 15, 43, 193, 55, 169, 158, 9, 51, 129, 216, 141, 235, 137, 129, 50, 108, 208, 37,
  131, 74, 184, 128, 127, 162, 239, 176, 101, 51, 16, 139, 93, 88, 62, 146, 213, 76, 170, 9, 55, 206, 134, 100,
  39, 119, 100, 68, 206, 78, 46, 251, 42, 154, 157, 124, 46, 255, 60, 27, 55, 123, 159, 102, 181, 121, 95, 60,
  77, 137, 240, 103, 233, 57, 14, 97, 254, 221, 183, 100, 40, 178, 92, 2, 72, 24, 100, 199, 140, 124, 229, 202,
  62, 21, 117, 133, 95, 125, 42, 0, 55, 125, 132, 68, 101, 139, 37, 59, 201, 131, 189, 77, 86, 0, 171, 45,
  69, 153, 36, 40, 22, 175, 84, 209, 81, 111, 169, 12, 236, 84, 45, 137, 19, 174, 202, 130, 58, 213, 115, 96,
  130, 171, 39, 124, 208, 80, 202, 159, 25, 143, 80, 213, 46, 209, 231, 193, 109, 80, 158, 111, 188, 221, 136, 171,
  186, 44, 187, 190, 79, 225, 98, 153, 160, 52, 157, 153, 238, 54, 178, 219, 103, 29, 23, 182, 116, 192, 44, 172,
  123, 224, 188, 211, 65, 87, 90, 179, 224, 163, 46, 248, 50, 222, 123, 20, 36, 0, 91, 70, 112, 175, 155, 92,
  213, 0, 132, 65, 36, 120, 181, 9, 215, 87, 124, 101, 76, 129, 82, 248, 39, 155, 238, 154, 87, 196, 18, 88,
  55, 111, 119, 75, 150, 174, 97, 198, 46, 47, 38, 36, 22, 186, 135, 118, 148, 89, 56, 84, 117, 42, 235, 139,
  43, 115, 109, 166, 56, 99, 53, 181, 61, 110, 105, 249, 167, 27, 79, 32, 195, 15, 5, 109, 173, 60, 96, 238,
  48, 255, 238, 20, 108, 229, 12, 234, 148, 64, 195, 200, 185, 83, 53, 87, 176, 154, 112, 216, 82, 137, 214, 26,
  60, 192, 222, 101, 7, 44, 66, 42, 188, 33, 108, 68, 124, 248, 169, 159, 210, 111, 19, 20, 144, 126, 165, 46,
  68, 167, 29, 88, 85, 121, 254, 150, 68, 89, 227, 162, 5, 190, 149, 190, 70, 99, 198, 28, 158, 229, 90, 189,
  237, 131, 132, 4, 36, 119, 164, 101, 18, 29, 228, 210, 139, 44, 255, 32, 165, 136, 217, 12, 38, 74, 236, 76,
  56, 154, 144, 111, 169, 201, 148, 117, 88, 181, 175, 198, 245, 68, 224, 208, 157, 44, 208, 102, 190, 123, 102, 168,
  86, 108, 119, 114, 183, 10, 99, 10, 146, 194, 120, 164, 247, 89, 108, 125, 137, 100, 186, 121, 159, 135, 89, 118,
  7, 29, 4, 143, 36, 161, 137, 18, 81, 137, 82, 189, 144, 96, 105, 181, 155, 229, 113, 235, 79, 55, 203, 190,
  48, 195, 18, 148, 84, 253, 192, 231, 48, 14, 79, 137, 194, 178, 141, 80, 15, 224, 135, 65, 35, 138, 128, 9,
  27, 104, 74, 146, 125, 66, 82, 24, 84, 203, 112, 120, 194, 170, 68, 77, 54, 238, 11, 125, 129, 110, 220, 152,
  174, 82, 93, 99, 99, 199, 184, 178, 198, 154, 74, 195, 101, 225, 185, 188, 141, 28, 185, 249, 143, 25, 150, 89,
  101, 231, 212, 133, 191, 154, 151, 181, 118, 25, 5, 77, 33, 47, 230, 192, 103, 45, 122, 231, 75, 213, 13, 140,
  35, 216, 171, 4, 109, 115, 26, 142, 144, 210, 39, 67, 137, 129, 248, 231, 21, 33, 10, 200, 147, 160, 53, 146,
  132, 85, 14, 102, 154, 21, 134, 5, 88, 224, 89, 88, 149, 5, 222, 134, 196, 42, 165, 189, 212, 73, 72, 10,
  99, 60, 196, 83, 186, 120, 170, 83, 166, 40, 236, 139, 48, 66, 19, 197, 12, 205, 97, 132, 228, 255, 77, 60,
  27, 5, 72, 110, 185, 104, 128, 38, 109, 201, 241, 36, 40, 13, 88, 75, 189, 104, 26, 98, 94, 125, 160, 52,
  24, 152, 222, 161, 104, 136, 33, 40, 51, 194, 242, 166, 239, 88, 136, 69, 108, 70, 65, 15, 225, 6, 121, 135,
  248, 17, 154, 19, 225, 8, 162, 60, 39, 194, 65, 55, 113, 40, 206, 15, 230, 147, 176, 56, 143, 148, 128, 167,
  52, 177, 145, 204, 207, 224, 28, 182, 88, 150, 87, 101, 193, 220, 42, 9, 105, 49, 159, 85, 67, 152, 203, 120,
  101, 42, 144, 154, 35, 90, 69, 56, 180, 46, 191, 242, 141, 160, 154, 228, 155, 72, 69, 221, 13, 138, 173, 254,
  11, 95, 120, 94, 98, 132, 164, 233, 141, 196, 30, 74, 20, 175, 210, 210, 153, 193, 87, 222, 162, 35, 36, 22,
  79, 163, 155, 72, 146, 69, 109, 181, 93, 33, 168, 83, 249, 32, 65, 53, 41, 206, 16, 2, 242, 207, 203, 209,
  135, 129, 142, 43, 15, 31, 104, 223, 64, 244, 55, 18, 22, 21, 216, 51, 93, 52, 15, 248, 143, 161, 81, 148,
  33, 27, 160, 144, 100, 193, 171, 242, 147, 32, 177, 17, 62, 131, 73, 210, 48, 50, 10, 138, 132, 166, 65, 243,
  241, 42, 176, 74, 73, 139, 122, 98, 149, 210, 119, 105, 68, 199, 0, 115, 32, 73, 72, 26, 10, 231, 24, 80,
  56, 35, 247, 213, 2, 40, 36, 214, 122, 14, 115, 64, 50, 187, 148, 4, 196, 134, 165, 211, 25, 135, 13, 86,
  9, 118, 132, 38, 165, 128, 237, 0, 133, 239, 131, 155, 73, 88, 93, 4, 118, 186, 209, 68, 137, 98, 205, 68,
  213, 26, 8, 97, 128, 89, 123, 6, 20, 96, 4, 246, 22, 120, 73, 50, 174, 151, 68, 137, 229, 159, 56, 158,
  224, 134, 36, 36, 133, 189, 165, 174, 81, 229, 164, 152, 91, 195, 166, 74, 185, 131, 255, 237, 230, 143, 38, 49,
  49, 5, 22, 184, 74, 149, 182, 182, 68, 141, 62, 202, 219, 205, 52, 163, 137, 229, 110, 93, 120, 38, 68, 48,
  102, 25, 229, 144, 96, 196, 164, 134, 141, 16, 183, 166, 65, 97, 35, 110, 213, 42, 69, 9, 168, 2, 161, 79,
  134, 130, 89, 171, 52, 60, 98, 58, 47, 86, 95, 131, 180, 225, 93, 19, 184, 233, 142, 9, 128, 119, 71, 156,
  187, 103, 115, 218, 102, 79, 48, 123, 53, 239, 102, 16, 129, 208, 32, 193, 60, 123, 121, 26, 165, 43, 81, 43,
  177, 60, 9, 242, 44, 34, 205, 131, 236, 34, 28, 216, 19, 217, 9, 204, 38, 234, 179, 136, 131, 255, 74, 154,
  16, 73, 144, 147, 251, 122, 178, 93, 4, 207, 212, 37, 215, 81, 178, 170, 251, 134, 38, 131, 101, 87, 7, 22,
  137, 233, 110, 10, 64, 93, 101, 36, 207, 221, 86, 148, 105, 186, 124, 254, 12, 18, 117, 185, 184, 183, 120, 219,
  126, 14, 48, 223, 56, 226, 220, 157, 6, 87, 166, 203, 86, 236, 173, 74, 151, 29, 199, 193, 176, 10, 100, 172,
  55, 120, 222, 215, 135, 209, 193, 155, 187, 99, 132, 103, 200, 135, 159, 130, 16, 113, 14, 63, 109, 105, 243, 78,
  130, 60, 123, 121, 26, 165, 203, 182, 180, 235, 95, 215, 148, 136, 228, 178, 236, 231, 38, 96, 233, 36, 204, 179,
  151, 103, 227, 171, 235, 133, 39, 218, 103, 189, 75, 157, 185, 207, 190, 250, 240, 86, 75, 65, 20, 108, 21, 20,
  42, 123, 102, 29, 228, 78, 215, 103, 134, 136, 218, 46, 109, 122, 202, 167, 36, 204, 179, 123, 194, 252, 186, 108,
  243, 28, 44, 117, 47, 90, 42, 148, 233, 90, 2, 34, 33, 63, 226, 60, 235, 27, 142, 42, 91, 107, 23, 156,
  87, 151, 75, 85, 92, 45, 9, 160, 143, 221, 36, 220, 82, 208, 218, 70, 191, 73, 152, 181, 66, 72, 181, 86,
  253, 86, 158, 143, 175, 70, 180, 142, 14, 23, 205, 115, 72, 24, 167, 130, 9, 6, 105, 33, 229, 181, 55, 234,
  165, 193, 174, 36, 155, 165, 180, 221, 146, 48, 177, 86, 179, 79, 219, 149, 27, 75, 24, 207, 114, 215, 12, 97,
  157, 192, 137, 31, 56, 1, 4, 35, 66, 141, 134, 231, 88, 133, 100, 61, 207, 113, 95, 73, 220, 9, 166, 224,
  133, 238, 153, 52, 193, 181, 146, 6, 113, 36, 180, 12, 88, 73, 220, 220, 147, 193, 54, 32, 137, 138, 145, 54,
  72, 2, 244, 129, 227, 151, 139, 215, 34, 250, 104, 34, 203, 3, 71, 48, 105, 144, 7, 19, 29, 107, 19, 72,
  31, 130, 53, 227, 104, 53, 103, 243, 44, 130, 52, 197, 0, 127, 150, 32, 130, 153, 202, 6, 77, 4, 115, 128,
  113, 106, 2, 41, 24, 108, 146, 61, 17, 140, 217, 208, 3, 34, 24, 49, 161, 192, 36, 200, 88, 176, 68, 139,
  136, 46, 193, 39, 203, 112, 106, 10, 134, 104, 193, 201, 11, 216, 89, 47, 1, 116, 159, 160, 12, 101, 168, 20,
  123, 81, 208, 8, 209, 199, 194, 95, 121, 28, 66, 127, 140, 69, 51, 108, 153, 138, 10, 37, 128, 238, 21, 97,
  87, 12, 167, 64, 180, 118, 36, 225, 249, 80, 1, 131, 71, 67, 232, 103, 141, 20, 83, 157, 16, 238, 4, 101,
  1, 255, 248, 88, 9, 164, 96, 139, 60, 40, 209, 90, 78, 187, 234, 39, 128, 238, 117, 225, 217, 211, 190, 116,
  199, 114, 64, 121, 104, 55, 249, 71, 130, 116, 111, 131, 7, 5, 184, 181, 251, 60, 10, 16, 76, 165, 86, 75,
  36, 24, 173, 170, 157, 37, 64, 48, 108, 125, 155, 121, 96, 226, 99, 185, 131, 192, 168, 104, 3, 165, 125, 105,
  203, 160, 199, 235, 50, 56, 1, 111, 2, 247, 197, 143, 181, 62, 138, 133, 102, 80, 20, 16, 27, 205, 193, 141,
  18, 64, 193, 78, 113, 245, 88, 107, 135, 182, 57, 72, 224, 202, 19, 61, 95, 143, 214, 128, 228, 242, 38, 161,
  20, 12, 246, 165, 77, 250, 235, 3, 78, 212, 196, 112, 55, 254, 178, 57, 20, 135, 69, 148, 150, 32, 133, 102,
  52, 85, 39, 166, 103, 47, 135, 249, 17, 5, 27, 76, 224, 69, 130, 33, 207, 136, 5
};

const unsigned sotto_tts_prosody_len = 3588;
const unsigned char sotto_tts_prosody[] = {
  83, 84, 80, 49, 191, 0, 30, 20, 33, 29, 255, 1, 17, 8, 0, 224, 0, 23, 8, 0, 96, 0, 10, 8,
  0, 48, 0, 14, 40, 0, 16, 0, 21, 40, 0, 8, 0, 255, 229, 253, 255, 47, 254, 0, 24, 1, 24, 0,
  21, 56, 0, 16, 0, 0, 8, 1, 8, 0, 255, 189, 253, 255, 48, 254, 255, 137, 253, 255, 111, 253, 8, 8,
  0, 40, 0, 0, 40, 0, 24, 0, 13, 24, 0, 8, 0, 255, 150, 254, 21, 72, 0, 8, 0, 255, 100, 254,
  255, 233, 253, 0, 120, 0, 8, 0, 255, 60, 254, 255, 94, 254, 255, 126, 254, 19, 8, 0, 24, 0, 10, 8,
  0, 16, 0, 2, 8, 0, 8, 0, 255, 4, 255, 255, 228, 254, 255, 86, 255, 18, 120, 0, 72, 0, 19, 24,
  0, 64, 0, 18, 56, 0, 24, 0, 0, 56, 1, 16, 0, 10, 8, 0, 8, 0, 255, 58, 254, 255, 215, 254,
  255, 223, 253, 0, 56, 1, 16, 0, 10, 8, 0, 8, 0, 255, 128, 254, 255, 227, 254, 0, 168, 1, 8, 0,
  255, 26, 254, 18, 88, 0, 8, 0, 255, 59, 254, 255, 92, 254, 255, 241, 254, 18, 216, 0, 24, 0, 19, 24,
  0, 16, 0, 10, 8, 0, 8, 0, 255, 163, 254, 255, 5, 255, 255, 254, 254, 255, 229, 254, 10, 8, 0, 248,
  5, 11, 8, 0, 192, 2, 13, 8, 0, 24, 1, 0, 56, 1, 144, 0, 0, 216, 0, 16, 0, 21, 24, 0,
  8, 0, 255, 160, 253, 255, 115, 253, 14, 24, 0, 8, 0, 255, 144, 253, 21, 24, 0, 8, 0, 255, 127, 253,
  0, 8, 1, 96, 0, 24, 8, 0, 24, 0, 21, 40, 0, 16, 0, 9, 8, 0, 8, 0, 255, 88, 253, 255,
  17, 253, 255, 84, 253, 21, 72, 0, 48, 0, 17, 24, 0, 16, 0, 9, 8, 0, 8, 0, 255, 101, 253, 255,
  1, 253, 20, 40, 0, 16, 0, 21, 40, 0, 8, 0, 255, 43, 253, 255, 239, 252, 9, 8, 0, 8, 0, 255,
  66, 253, 255, 19, 253, 20, 40, 0, 8, 0, 255, 101, 253, 17, 56, 0, 8, 0, 255, 31, 253, 255, 70, 253,
  14, 40, 0, 8, 0, 255, 163, 253, 255, 67, 253, 0, 104, 2, 120, 0, 24, 8, 0, 32, 0, 2, 8, 0,
  24, 0, 21, 40, 0, 8, 0, 255, 109, 253, 5, 8, 0, 8, 0, 255, 46, 253, 255, 89, 253, 255, 28, 253,
  21, 40, 0, 16, 0, 2, 8, 0, 8, 0, 255, 60, 253, 255, 7, 253, 21, 56, 0, 24, 0, 7, 8, 0,
  16, 0, 2, 8, 0, 8, 0, 255, 60, 253, 255, 225, 252, 255, 201, 252, 2, 8, 0, 32, 0, 21, 88, 0,
  24, 0, 7, 8, 0, 16, 0, 14, 40, 0, 8, 0, 255, 7, 253, 255, 113, 253, 255, 35, 253, 255, 118, 253,
  21, 88, 0, 8, 0, 255, 250, 252, 255, 72, 253, 21, 24, 0, 8, 0, 255, 52, 253, 255, 93, 253, 12, 8,
  0, 8, 1, 17, 24, 0, 40, 0, 7, 8, 0, 32, 0, 26, 8, 0, 8, 0, 255, 101, 253, 0, 224, 0,
  16, 0, 14, 40, 0, 8, 0, 255, 87, 253, 255, 10, 253, 255, 217, 252, 255, 177, 253, 4, 8, 0, 216, 0,
  2, 8, 0, 184, 0, 0, 224, 0, 88, 0, 13, 24, 0, 56, 0, 0, 120, 0, 32, 0, 0, 24, 0, 8,
  0, 255, 41, 253, 21, 40, 0, 16, 0, 8, 8, 0, 8, 0, 255, 1, 253, 255, 145, 253, 255, 132, 253, 21,
  56, 0, 16, 0, 21, 40, 0, 8, 0, 255, 2, 253, 255, 110, 253, 255, 18, 253, 21, 56, 0, 8, 0, 255,
  108, 253, 18, 88, 0, 8, 0, 255, 4, 253, 15, 24, 0, 8, 0, 255, 49, 253, 255, 241, 252, 18, 24, 0,
  48, 0, 0, 112, 1, 32, 0, 0, 88, 1, 24, 0, 14, 40, 0, 16, 0, 17, 72, 0, 8, 0, 255, 33,
  253, 255, 247, 252, 255, 87, 253, 255, 210, 252, 22, 8, 0, 8, 0, 255, 25, 253, 255, 70, 253, 13, 24, 0,
  32, 0, 0, 104, 1, 16, 0, 24, 8, 0, 8, 0, 255, 115, 253, 255, 204, 252, 0, 104, 2, 8, 0, 255,
  23, 253, 255, 59, 253, 0, 88, 1, 8, 0, 255, 78, 253, 255, 1, 253, 0, 232, 1, 16, 0, 18, 24, 0,
  8, 0, 255, 61, 253, 255, 109, 253, 17, 40, 0, 8, 0, 255, 83, 253, 255, 30, 253, 255, 126, 253, 0, 120,
  1, 136, 0, 0, 72, 0, 32, 0, 20, 56, 0, 24, 0, 0, 48, 0, 16, 0, 21, 40, 0, 8, 0, 255,
  160, 252, 255, 225, 252, 255, 95, 252, 255, 249, 252, 20, 72, 0, 64, 0, 18, 24, 0, 24, 0, 0, 248, 0,
  16, 0, 21, 56, 0, 8, 0, 255, 51, 253, 255, 235, 252, 255, 215, 252, 0, 168, 0, 8, 0, 255, 17, 253,
  0, 208, 0, 16, 0, 9, 8, 0, 8, 0, 255, 204, 253, 255, 120, 253, 21, 24, 0, 8, 0, 255, 103, 253,
  255, 2, 253, 24, 8, 0, 16, 0, 21, 40, 0, 8, 0, 255, 209, 252, 255, 32, 253, 9, 8, 0, 8, 0,
  255, 206, 252, 17, 24, 0, 8, 0, 255, 249, 252, 255, 161, 252, 24, 8, 0, 8, 0, 255, 5, 253, 15, 24,
  0, 8, 0, 255, 83, 252, 255, 165, 252, 12, 8, 0, 168, 0, 7, 8, 0, 72, 0, 21, 24, 0, 40, 0,
  0, 144, 1, 24, 0, 0, 112, 1, 16, 0, 3, 8, 0, 8, 0, 255, 166, 253, 255, 108, 253, 255, 26, 253,
  0, 56, 2, 8, 0, 255, 114, 253, 255, 35, 253, 24, 8, 0, 8, 0, 255, 160, 253, 8, 8, 0, 16, 0,
  0, 0, 2, 8, 0, 255, 124, 253, 255, 164, 253, 255, 226, 253, 6, 8, 0, 80, 0, 21, 32, 0, 72, 0,
  17, 24, 0, 16, 0, 0, 88, 2, 8, 0, 255, 100, 253, 255, 49, 253, 3, 8, 0, 40, 0, 0, 48, 2,
  32, 0, 0, 232, 1, 24, 0, 0, 48, 1, 8, 0, 255, 77, 253, 14, 56, 0, 8, 0, 255, 59, 253, 255,
  38, 253, 255, 105, 253, 255, 27, 253, 22, 8, 0, 8, 0, 255, 12, 253, 255, 169, 252, 255, 113, 253, 22, 8,
  0, 8, 0, 255, 136, 253, 255, 58, 253, 26, 8, 0, 32, 0, 5, 8, 0, 8, 0, 255, 212, 252, 17, 24,
  0, 8, 0, 255, 201, 252, 13, 56, 0, 8, 0, 255, 136, 252, 255, 96, 252, 13, 8, 0, 160, 0, 0, 56,
  1, 24, 0, 0, 248, 0, 8, 0, 255, 150, 253, 9, 8, 0, 8, 0, 255, 136, 253, 255, 203, 253, 2, 8,
  0, 96, 0, 27, 200, 0, 64, 0, 7, 8, 0, 24, 0, 20, 24, 0, 16, 0, 24, 8, 0, 8, 0, 255,
  88, 253, 255, 133, 253, 255, 77, 253, 24, 8, 0, 24, 0, 21, 40, 0, 8, 0, 255, 109, 253, 0, 40, 2,
  8, 0, 255, 92, 253, 255, 35, 253, 4, 8, 0, 8, 0, 255, 80, 253, 255, 47, 253, 17, 88, 0, 8, 0,
  255, 83, 253, 18, 168, 0, 8, 0, 255, 121, 253, 12, 56, 0, 8, 0, 255, 141, 253, 255, 224, 253, 27, 168,
  0, 16, 0, 20, 24, 0, 8, 0, 255, 36, 253, 255, 14, 253, 17, 56, 0, 8, 0, 255, 23, 253, 18, 72,
  0, 8, 0, 255, 40, 253, 255, 81, 253, 26, 24, 0, 152, 1, 24, 8, 0, 48, 0, 21, 40, 0, 16, 0,
  13, 56, 0, 8, 0, 255, 46, 253, 255, 75, 253, 13, 24, 0, 16, 0, 0, 216, 0, 8, 0, 255, 109, 253,
  255, 53, 253, 4, 8, 0, 8, 0, 255, 116, 253, 255, 154, 253, 17, 24, 0, 96, 0, 21, 24, 0, 64, 0,
  7, 8, 0, 24, 0, 0, 112, 1, 8, 0, 255, 150, 253, 0, 0, 2, 8, 0, 255, 63, 253, 255, 128, 253,
  0, 128, 1, 16, 0, 0, 72, 1, 8, 0, 255, 96, 253, 255, 11, 253, 0, 120, 2, 16, 0, 0, 88, 2,
  8, 0, 255, 95, 253, 255, 15, 253, 255, 143, 253, 12, 24, 0, 8, 0, 255, 88, 253, 3, 8, 0, 16, 0,
  0, 104, 0, 8, 0, 255, 82, 253, 255, 21, 253, 255, 105, 253, 0, 120, 2, 0, 1, 0, 88, 2, 248, 0,
  7, 8, 0, 168, 0, 2, 8, 0, 112, 0, 21, 56, 0, 80, 0, 21, 40, 0, 64, 0, 12, 72, 0, 48,
  0, 3, 8, 0, 24, 0, 0, 8, 1, 16, 0, 21, 24, 0, 8, 0, 255, 108, 253, 255, 36, 253, 255, 136,
  253, 0, 200, 1, 16, 0, 14, 88, 0, 8, 0, 255, 186, 252, 255, 30, 253, 255, 60, 253, 9, 8, 0, 8,
  0, 255, 111, 253, 255, 32, 253, 0, 8, 1, 8, 0, 255, 103, 253, 255, 224, 253, 12, 24, 0, 8, 0, 255,
  87, 253, 21, 72, 0, 8, 0, 255, 11, 253, 13, 24, 0, 8, 0, 255, 24, 253, 255, 70, 253, 18, 40, 0,
  48, 0, 14, 88, 0, 16, 0, 20, 32, 0, 8, 0, 255, 245, 252, 255, 147, 252, 0, 16, 2, 8, 0, 255,
  69, 253, 13, 56, 0, 8, 0, 255, 42, 253, 14, 120, 0, 8, 0, 255, 90, 252, 255, 8, 253, 255, 37, 253,
  3, 8, 0, 72, 0, 20, 24, 0, 40, 0, 13, 40, 0, 24, 0, 12, 24, 0, 8, 0, 255, 230, 252, 4,
  8, 0, 8, 0, 255, 78, 253, 255, 34, 253, 21, 88, 0, 8, 0, 255, 23, 253, 255, 149, 253, 4, 8, 0,
  24, 0, 13, 88, 0, 16, 0, 14, 88, 0, 8, 0, 255, 207, 252, 255, 10, 253, 255, 126, 252, 255, 77, 253,
  255, 0, 253, 255, 183, 252, 255, 98, 253, 21, 40, 0, 32, 0, 4, 8, 0, 16, 0, 20, 24, 0, 8, 0,
  255, 7, 253, 255, 207, 252, 0, 200, 1, 8, 0, 255, 15, 253, 255, 154, 252, 2, 8, 0, 8, 0, 255, 62,
  253, 20, 56, 0, 8, 0, 255, 5, 253, 255, 193, 252, 8, 8, 0, 0, 1, 0, 40, 0, 32, 0, 15, 24,
  0, 16, 0, 21, 72, 0, 8, 0, 255, 47, 254, 255, 211, 253, 21, 72, 0, 8, 0, 255, 250, 253, 255, 203,
  253, 0, 168, 0, 160, 0, 14, 40, 0, 8, 0, 255, 19, 254, 0, 144, 0, 128, 0, 0, 120, 0, 104, 0,
  21, 56, 0, 32, 0, 0, 88, 0, 16, 0, 0, 56, 0, 8, 0, 255, 195, 253, 255, 247, 253, 12, 8, 0,
  8, 0, 255, 249, 253, 255, 172, 253, 21, 72, 0, 56, 0, 20, 40, 0, 8, 0, 255, 173, 253, 13, 24, 0,
  24, 0, 0, 56, 0, 16, 0, 20, 72, 0, 8, 0, 255, 179, 253, 255, 106, 253, 255, 226, 253, 14, 72, 0,
  16, 0, 20, 56, 0, 8, 0, 255, 120, 253, 255, 50, 253, 255, 131, 253, 14, 88, 0, 8, 0, 255, 213, 253,
  255, 178, 253, 24, 8, 0, 16, 0, 21, 40, 0, 8, 0, 255, 215, 253, 255, 40, 254, 255, 40, 254, 12, 8,
  0, 8, 0, 255, 234, 253, 21, 72, 0, 8, 0, 255, 139, 253, 255, 181, 253, 20, 88, 0, 40, 0, 0, 200,
  0, 16, 0, 14, 104, 0, 8, 0, 255, 252, 253, 255, 204, 253, 0, 232, 0, 8, 0, 255, 146, 253, 13, 40,
  0, 8, 0, 255, 7, 254, 255, 184, 253, 21, 40, 0, 8, 0, 255, 212, 253, 0, 208, 0, 8, 0, 255, 23,
  254, 255, 100, 254, 14, 40, 0, 8, 0, 255, 67, 254, 21, 24, 0, 8, 0, 255, 62, 254, 21, 40, 0, 8,
  0, 255, 249, 253, 21, 56, 0, 8, 0, 255, 47, 254, 255, 6, 254, 255, 0, 2, 40, 0, 24, 3, 14, 8,
  0, 180, 0, 4, 8, 0, 24, 0, 19, 8, 0, 12, 0, 255, 44, 0, 44, 0, 43, 0, 255, 39, 0, 56,
  0, 76, 0, 2, 24, 0, 60, 0, 6, 8, 0, 24, 0, 10, 8, 0, 12, 0, 255, 69, 0, 84, 0, 94,
  0, 255, 98, 0, 98, 0, 95, 0, 0, 8, 0, 24, 0, 1, 8, 0, 12, 0, 255, 78, 0, 81, 0, 80,
  0, 255, 61, 0, 62, 0, 59, 0, 255, 70, 0, 82, 0, 92, 0, 10, 8, 0, 24, 0, 1, 8, 0, 12,
  0, 255, 82, 0, 80, 0, 74, 0, 255, 65, 0, 72, 0, 78, 0, 18, 8, 0, 36, 0, 12, 8, 0, 24,
  0, 1, 8, 0, 12, 0, 255, 41, 0, 36, 0, 28, 0, 255, 22, 0, 19, 0, 19, 0, 255, 61, 0, 58,
  0, 53, 0, 10, 24, 0, 24, 0, 4, 152, 0, 12, 0, 255, 74, 0, 68, 0, 57, 0, 255, 36, 0, 39,
  0, 40, 0, 255, 28, 0, 25, 0, 22, 0, 7, 88, 0, 152, 1, 7, 56, 0, 180, 0, 7, 24, 0, 36,
  0, 4, 216, 0, 12, 0, 255, 254, 255, 251, 255, 251, 255, 8, 248, 255, 12, 0, 255, 253, 255, 4, 0, 13,
  0, 255, 38, 0, 27, 0, 254, 255, 5, 8, 0, 24, 0, 14, 40, 0, 12, 0, 255, 13, 0, 12, 0, 12,
  0, 255, 254, 255, 252, 255, 252, 255, 4, 216, 0, 84, 0, 0, 8, 0, 48, 0, 18, 8, 0, 12, 0, 255,
  13, 0, 11, 0, 9, 0, 5, 24, 0, 24, 0, 14, 72, 0, 12, 0, 255, 32, 0, 31, 0, 27, 0, 255,
  8, 0, 5, 0, 254, 255, 255, 2, 0, 0, 0, 253, 255, 8, 8, 0, 24, 0, 9, 8, 0, 12, 0, 255,
  38, 0, 48, 0, 54, 0, 255, 25, 0, 31, 0, 39, 0, 255, 15, 0, 15, 0, 12, 0, 8, 8, 0, 24,
  0, 12, 8, 0, 12, 0, 255, 11, 0, 2, 0, 4, 0, 255, 36, 0, 35, 0, 24, 0, 255, 232, 255, 225,
  255, 231, 255, 1, 8, 0, 108, 0, 16, 8, 0, 72, 0, 4, 40, 0, 36, 0, 18, 8, 0, 12, 0, 255,
  12, 0, 12, 0, 12, 0, 14, 56, 0, 12, 0, 255, 27, 0, 26, 0, 22, 0, 255, 57, 0, 51, 0, 49,
  0, 5, 8, 0, 12, 0, 255, 17, 0, 16, 0, 14, 0, 3, 56, 0, 12, 0, 255, 37, 0, 36, 0, 32,
  0, 255, 24, 0, 23, 0, 19, 0, 4, 72, 0, 12, 0, 255, 18, 0, 17, 0, 15, 0, 15, 56, 0, 12,
  0, 255, 15, 0, 13, 0, 9, 0, 255, 252, 255, 249, 255, 246, 255, 8, 8, 0, 96, 0, 5, 8, 0, 36,
  0, 3, 56, 0, 24, 0, 14, 56, 0, 12, 0, 255, 20, 0, 23, 0, 26, 0, 255, 2, 0, 1, 0, 255,
  255, 255, 36, 0, 38, 0, 40, 0, 10, 8, 0, 36, 0, 9, 248, 255, 12, 0, 255, 24, 0, 21, 0, 14,
  0, 9, 8, 0, 12, 0, 255, 51, 0, 61, 0, 68, 0, 255, 30, 0, 38, 0, 48, 0, 18, 8, 0, 12,
  0, 255, 32, 0, 31, 0, 26, 0, 255, 59, 0, 57, 0, 52, 0, 2, 24, 0, 12, 0, 255, 41, 0, 39,
  0, 39, 0, 255, 11, 0, 11, 0, 12, 0, 1, 8, 0, 72, 0, 6, 8, 0, 36, 0, 18, 8, 0, 24,
  0, 7, 120, 0, 12, 0, 255, 19, 0, 18, 0, 17, 0, 255, 30, 0, 27, 0, 25, 0, 255, 36, 0, 34,
  0, 31, 0, 7, 120, 0, 12, 0, 255, 36, 0, 36, 0, 34, 0, 6, 24, 0, 12, 0, 255, 45, 0, 45,
  0, 41, 0, 255, 56, 0, 56, 0, 52, 0, 12, 8, 0, 96, 0, 10, 8, 0, 84, 0, 9, 8, 0, 36,
  0, 4, 8, 0, 24, 0, 5, 8, 0, 12, 0, 255, 85, 0, 82, 0, 79, 0, 255, 41, 0, 38, 0, 34,
  0, 255, 31, 0, 32, 0, 27, 0, 7, 120, 0, 24, 0, 5, 24, 0, 12, 0, 255, 39, 0, 48, 0, 59,
  0, 255, 18, 0, 26, 0, 36, 0, 6, 8, 0, 12, 0, 255, 36, 0, 48, 0, 61, 0, 255, 48, 0, 61,
  0, 77, 0, 255, 38, 0, 38, 0, 38, 0, 18, 8, 0, 24, 0, 3, 136, 0, 12, 0, 255, 44, 0, 45,
  0, 47, 0, 255, 62, 0, 66, 0, 69, 0, 255, 78, 0, 76, 0, 70, 0, 2, 56, 0, 44, 1, 3, 56,
  0, 144, 0, 10, 8, 0, 72, 0, 16, 8, 0, 48, 0, 4, 224, 0, 36, 0, 8, 248, 255, 12, 0, 255,
  24, 0, 21, 0, 18, 0, 9, 8, 0, 12, 0, 255, 42, 0, 52, 0, 56, 0, 255, 27, 0, 30, 0, 34,
  0, 255, 19, 0, 255, 255, 251, 255, 14, 24, 0, 12, 0, 255, 30, 0, 23, 0, 25, 0, 255, 0, 0, 253,
  255, 250, 255, 4, 224, 0, 48, 0, 5, 8, 0, 12, 0, 255, 252, 255, 249, 255, 248, 255, 10, 24, 0, 24,
  0, 12, 8, 0, 12, 0, 255, 11, 0, 9, 0, 7, 0, 255, 30, 0, 24, 0, 15, 0, 255, 0, 0, 253,
  255, 248, 255, 9, 248, 255, 12, 0, 255, 246, 255, 253, 255, 2, 0, 255, 237, 255, 226, 255, 233, 255, 10, 24,
  0, 132, 0, 12, 8, 0, 48, 0, 10, 8, 0, 24, 0, 14, 8, 0, 12, 0, 255, 24, 0, 25, 0, 27,
  0, 255, 37, 0, 40, 0, 42, 0, 18, 8, 0, 12, 0, 255, 15, 0, 14, 0, 13, 0, 255, 30, 0, 27,
  0, 21, 0, 18, 8, 0, 36, 0, 0, 24, 0, 24, 0, 10, 8, 0, 12, 0, 255, 37, 0, 40, 0, 44,
  0, 255, 22, 0, 20, 0, 18, 0, 255, 63, 0, 57, 0, 51, 0, 3, 104, 0, 12, 0, 255, 46, 0, 39,
  0, 29, 0, 14, 8, 0, 12, 0, 255, 54, 0, 47, 0, 35, 0, 15, 56, 0, 12, 0, 255, 61, 0, 58,
  0, 52, 0, 255, 88, 0, 83, 0, 73, 0, 18, 8, 0, 12, 0, 255, 0, 0, 253, 255, 253, 255, 255, 18,
  0, 16, 0, 13, 0, 3, 72, 0, 252, 0, 19, 8, 0, 120, 0, 3, 8, 0, 36, 0, 5, 8, 0, 24,
  0, 11, 24, 0, 12, 0, 255, 237, 255, 230, 255, 227, 255, 255, 244, 255, 246, 255, 250, 255, 255, 242, 255, 248,
  255, 254, 255, 4, 184, 0, 24, 0, 2, 72, 0, 12, 0, 255, 251, 255, 249, 255, 247, 255, 255, 242, 255, 241,
  255, 238, 255, 15, 24, 0, 24, 0, 10, 56, 0, 12, 0, 255, 17, 0, 16, 0, 14, 0, 255, 244, 255, 243,
  255, 240, 255, 3, 40, 0, 24, 0, 12, 40, 0, 12, 0, 255, 236, 255, 234, 255, 232, 255, 255, 218, 255, 216,
  255, 216, 255, 255, 242, 255, 240, 255, 238, 255, 4, 248, 0, 96, 0, 9, 8, 0, 72, 0, 11, 40, 0, 60,
  0, 14, 8, 0, 36, 0, 2, 136, 0, 24, 0, 12, 8, 0, 12, 0, 255, 242, 255, 243, 255, 245, 255, 255,
  18, 0, 23, 0, 23, 0, 255, 12, 0, 18, 0, 19, 0, 14, 40, 0, 12, 0, 255, 10, 0, 15, 0, 16,
  0, 255, 0, 0, 3, 0, 2, 0, 255, 9, 0, 17, 0, 24, 0, 3, 56, 0, 12, 0, 255, 244, 255, 245,
  255, 247, 255, 255, 250, 255, 251, 255, 255, 255, 14, 8, 0, 12, 0, 255, 231, 255, 223, 255, 233, 255, 14, 56,
  0, 12, 0, 255, 247, 255, 233, 255, 237, 255, 255, 230, 255, 222, 255, 234, 255, 0, 8, 0, 132, 0, 18, 8,
  0, 36, 0, 12, 24, 0, 24, 0, 4, 104, 0, 12, 0, 255, 0, 0, 254, 255, 252, 255, 255, 249, 255, 248,
  255, 246, 255, 255, 230, 255, 230, 255, 233, 255, 12, 8, 0, 36, 0, 2, 72, 0, 12, 0, 255, 8, 0, 5,
  0, 1, 0, 2, 232, 0, 12, 0, 255, 252, 255, 251, 255, 248, 255, 255, 12, 0, 7, 0, 4, 0, 12, 24,
  0, 24, 0, 10, 24, 0, 12, 0, 255, 29, 0, 25, 0, 19, 0, 255, 10, 0, 8, 0, 6, 0, 2, 72,
  0, 12, 0, 255, 17, 0, 13, 0, 8, 0, 11, 56, 0, 12, 0, 255, 254, 255, 254, 255, 253, 255, 255, 236,
  255, 233, 255, 231, 255, 11, 40, 0, 48, 0, 6, 88, 0, 36, 0, 14, 8, 0, 12, 0, 255, 251, 255, 251,
  255, 0, 0, 10, 24, 0, 12, 0, 255, 7, 0, 9, 0, 13, 0, 255, 254, 255, 254, 255, 1, 0, 255, 6,
  0, 9, 0, 14, 0, 255, 8, 0, 12, 0, 19, 0
};

const unsigned sotto_tts_wordunits_len = 5197;
const unsigned char sotto_tts_wordunits[] = {
  83, 84, 87, 49, 34, 37, 36, 204, 54, 135, 43, 96, 0, 16, 246, 90, 234, 60, 26, 155, 146, 104, 193, 45,
  111, 130, 209, 194, 94, 37, 239, 2, 132, 55, 35, 37, 241, 82, 207, 211, 97, 41, 49, 218, 144, 202, 199, 41,
  49, 158, 63, 104, 54, 45, 239, 50, 233, 66, 38, 45, 47, 154, 193, 218, 26, 50, 45, 134, 148, 227, 80, 27,
  159, 84, 98, 56, 248, 24, 152, 134, 212, 240, 227, 52, 151, 134, 74, 40, 185, 176, 150, 7, 47, 62, 33, 172,
  86, 47, 14, 245, 92, 69, 111, 150, 144, 124, 22, 61, 111, 150, 200, 201, 65, 61, 175, 158, 157, 78, 249, 62,
  173, 158, 220, 15, 203, 59, 163, 22, 156, 29, 80, 64, 19, 74, 31, 101, 138, 69, 44, 15, 219, 223, 24, 142,
  8, 211, 207, 118, 120, 134, 10, 83, 80, 185, 249, 139, 15, 66, 208, 232, 210, 133, 16, 2, 207, 7, 120, 128,
  10, 156, 8, 119, 86, 155, 48, 176, 41, 101, 212, 138, 247, 160, 232, 12, 129, 138, 55, 66, 162, 94, 169, 140,
  248, 41, 243, 140, 142, 138, 247, 67, 128, 26, 144, 140, 119, 129, 92, 64, 161, 140, 119, 129, 69, 252, 243, 142,
  55, 133, 136, 174, 172, 146, 56, 107, 2, 243, 185, 146, 183, 190, 98, 248, 17, 135, 49, 143, 167, 87, 15, 149,
  143, 22, 121, 77, 167, 150, 84, 220, 162, 219, 198, 150, 151, 135, 135, 23, 187, 150, 151, 7, 214, 136, 163, 148,
  55, 138, 25, 203, 211, 148, 22, 6, 107, 214, 198, 141, 239, 175, 40, 160, 104, 150, 40, 29, 193, 65, 175, 51,
  70, 135, 229, 236, 116, 217, 2, 23, 56, 148, 222, 185, 4, 110, 113, 190, 75, 145, 15, 43, 130, 57, 80, 154,
  139, 46, 198, 50, 232, 80, 207, 73, 130, 33, 61, 199, 12, 200, 153, 195, 63, 133, 83, 243, 170, 88, 220, 107,
  144, 242, 170, 112, 208, 217, 16, 242, 14, 43, 5, 213, 30, 242, 38, 226, 137, 239, 27, 242, 38, 194, 181, 182,
  83, 18, 11, 13, 186, 106, 158, 242, 122, 20, 216, 179, 156, 242, 102, 73, 191, 138, 88, 178, 214, 216, 15, 148,
  27, 211, 250, 249, 32, 44, 148, 243, 66, 30, 26, 177, 31, 212, 198, 85, 200, 189, 154, 212, 114, 155, 178, 245,
  81, 212, 178, 127, 109, 6, 252, 51, 106, 241, 27, 176, 127, 52, 97, 58, 231, 112, 90, 200, 101, 54, 61, 156,
  1, 57, 248, 236, 194, 113, 163, 217, 32, 4, 16, 4, 232, 40, 181, 56, 71, 40, 21, 24, 207, 59, 47, 61,
  223, 217, 208, 145, 231, 65, 184, 232, 252, 207, 73, 30, 12, 137, 79, 196, 44, 215, 234, 152, 51, 44, 224, 68,
  204, 136, 37, 192, 200, 25, 237, 136, 143, 99, 100, 111, 232, 120, 65, 193, 248, 25, 13, 121, 67, 132, 29, 55,
  42, 121, 181, 170, 113, 218, 79, 105, 181, 254, 121, 112, 0, 232, 242, 28, 77, 83, 1, 96, 148, 22, 134, 19,
  196, 198, 52, 53, 38, 84, 135, 208, 190, 140, 52, 84, 120, 10, 237, 132, 248, 45, 46, 122, 147, 114, 180, 245,
  10, 106, 249, 111, 93, 181, 11, 122, 217, 101, 192, 101, 241, 73, 245, 12, 38, 116, 96, 201, 98, 159, 127, 101,
  1, 138, 48, 5, 228, 35, 37, 229, 49, 250, 93, 161, 11, 170, 26, 96, 61, 160, 36, 204, 205, 9, 255, 224,
  119, 204, 209, 232, 163, 60, 105, 173, 174, 68, 240, 47, 137, 19, 240, 217, 197, 45, 137, 155, 189, 17, 170, 14,
  121, 155, 157, 249, 113, 115, 104, 67, 162, 109, 57, 37, 24, 31, 117, 161, 94, 2, 128, 248, 192, 67, 209, 6,
  130, 228, 49, 87, 179, 231, 247, 52, 197, 51, 123, 94, 57, 177, 217, 194, 209, 41, 121, 173, 248, 104, 51, 9,
  121, 245, 76, 150, 51, 11, 121, 245, 44, 146, 176, 11, 121, 121, 184, 239, 144, 40, 121, 149, 255, 145, 76, 110,
  105, 223, 153, 59, 206, 250, 40, 99, 67, 226, 81, 129, 169, 92, 209, 124, 12, 57, 230, 55, 158, 46, 127, 211,
  69, 52, 17, 155, 229, 152, 142, 72, 144, 135, 144, 129, 100, 64, 142, 7, 250, 237, 112, 60, 142, 204, 206, 240,
  67, 144, 151, 6, 109, 253, 187, 45, 177, 165, 224, 78, 136, 29, 49, 121, 82, 160, 96, 25, 49, 249, 74, 211,
  119, 21, 241, 101, 198, 192, 247, 17, 175, 52, 238, 153, 8, 10, 171, 21, 126, 111, 248, 235, 154, 184, 7, 63,
  209, 20, 84, 105, 107, 76, 171, 188, 158, 188, 3, 165, 184, 244, 160, 19, 116, 44, 156, 132, 90, 241, 145, 37,
  113, 20, 27, 24, 138, 63, 84, 68, 150, 227, 255, 151, 229, 80, 34, 88, 134, 245, 119, 120, 32, 66, 93, 64,
  109, 45, 111, 110, 219, 39, 160, 33, 111, 201, 142, 202, 145, 29, 239, 140, 126, 101, 248, 25, 47, 184, 48, 212,
  181, 25, 45, 51, 154, 242, 128, 29, 109, 86, 62, 91, 108, 41, 237, 113, 77, 172, 196, 42, 233, 127, 92, 19,
  101, 62, 37, 185, 36, 128, 15, 4, 154, 95, 180, 248, 227, 48, 144, 195, 208, 50, 76, 8, 219, 151, 13, 3,
  225, 24, 211, 90, 135, 36, 129, 128, 130, 255, 146, 124, 36, 228, 252, 102, 155, 39, 48, 21, 4, 231, 42, 160,
  116, 69, 186, 75, 208, 129, 79, 223, 158, 115, 173, 97, 74, 101, 176, 166, 209, 241, 33, 115, 150, 141, 192, 158,
  29, 49, 168, 97, 202, 229, 29, 49, 40, 218, 52, 79, 29, 111, 237, 224, 14, 213, 29, 111, 237, 224, 14, 63,
  25, 111, 136, 104, 175, 213, 29, 47, 154, 4, 52, 103, 33, 175, 214, 217, 39, 31, 38, 41, 134, 105, 111, 245,
  24, 27, 45, 81, 244, 174, 168, 155, 76, 117, 246, 225, 32, 151, 134, 45, 150, 212, 148, 17, 27, 72, 102, 136,
  160, 196, 13, 31, 24, 166, 104, 128, 127, 21, 29, 33, 5, 253, 166, 151, 217, 27, 158, 41, 216, 78, 194, 45,
  94, 169, 49, 160, 26, 5, 120, 106, 49, 35, 210, 44, 156, 107, 49, 7, 173, 114, 20, 173, 196, 39, 12, 128,
  151, 47, 222, 99, 80, 191, 152, 87, 207, 227, 183, 227, 146, 88, 15, 154, 2, 251, 140, 87, 207, 216, 130, 228,
  136, 23, 93, 211, 60, 30, 129, 19, 50, 1, 67, 19, 174, 140, 46, 129, 232, 16, 28, 202, 129, 64, 110, 86,
  146, 142, 243, 123, 137, 12, 112, 236, 75, 230, 180, 85, 4, 109, 115, 204, 148, 199, 154, 151, 143, 9, 186, 154,
  148, 55, 111, 72, 28, 249, 144, 55, 239, 58, 7, 208, 144, 23, 188, 118, 229, 152, 144, 23, 212, 221, 66, 188,
  146, 183, 62, 45, 52, 137, 152, 55, 68, 140, 17, 200, 158, 23, 131, 32, 226, 193, 160, 22, 131, 138, 155, 173,
  157, 50, 182, 61, 189, 35, 158, 105, 175, 182, 155, 165, 146, 118, 147, 211, 225, 9, 34, 160, 240, 137, 69, 235,
  205, 201, 213, 194, 0, 98, 78, 188, 62, 65, 22, 98, 78, 188, 126, 46, 133, 93, 77, 140, 96, 250, 214, 106,
  77, 76, 119, 131, 235, 82, 205, 139, 169, 63, 236, 121, 204, 139, 73, 122, 90, 141, 72, 202, 240, 81, 134, 104,
  73, 250, 171, 187, 36, 98, 77, 235, 19, 121, 123, 79, 76, 123, 70, 163, 104, 87, 204, 187, 94, 123, 185, 93,
  204, 219, 27, 98, 21, 95, 205, 123, 125, 1, 243, 95, 79, 123, 177, 146, 18, 158, 207, 170, 231, 128, 83, 62,
  203, 150, 152, 39, 103, 32, 210, 227, 74, 161, 195, 243, 81, 215, 217, 233, 50, 157, 222, 65, 57, 248, 140, 60,
  137, 164, 57, 2, 120, 90, 216, 225, 104, 176, 56, 42, 170, 65, 152, 32, 96, 221, 33, 69, 168, 76, 166, 153,
  229, 162, 245, 166, 58, 57, 98, 71, 23, 193, 116, 27, 218, 65, 20, 5, 131, 232, 7, 15, 105, 111, 190, 16,
  116, 72, 137, 117, 107, 154, 59, 136, 137, 209, 197, 37, 50, 172, 137, 245, 48, 155, 48, 202, 121, 195, 94, 237,
  193, 235, 121, 195, 150, 17, 23, 232, 121, 23, 142, 21, 102, 10, 122, 11, 145, 36, 10, 11, 122, 175, 137, 149,
  142, 9, 106, 227, 46, 182, 145, 239, 121, 39, 83, 60, 246, 239, 121, 63, 243, 25, 130, 175, 121, 239, 189, 127,
  229, 205, 121, 17, 141, 142, 94, 218, 105, 155, 105, 109, 60, 34, 53, 17, 137, 45, 196, 36, 212, 2, 216, 64,
  48, 68, 129, 192, 37, 147, 161, 38, 164, 192, 141, 85, 45, 71, 73, 194, 123, 124, 173, 7, 11, 130, 45, 102,
  248, 35, 235, 52, 251, 77, 129, 11, 28, 170, 161, 88, 130, 93, 218, 42, 124, 216, 97, 230, 154, 180, 221, 125,
  99, 244, 168, 184, 196, 205, 69, 232, 88, 104, 62, 108, 124, 42, 25, 46, 77, 73, 232, 137, 39, 55, 214, 52,
  205, 137, 39, 219, 66, 196, 173, 137, 155, 107, 32, 221, 143, 121, 145, 82, 166, 8, 106, 105, 11, 164, 7, 202,
  142, 121, 211, 98, 20, 63, 109, 137, 17, 95, 187, 45, 79, 121, 179, 12, 149, 107, 109, 121, 95, 86, 189, 229,
  141, 121, 121, 84, 90, 93, 170, 121, 149, 139, 101, 205, 245, 89, 87, 149, 57, 62, 226, 217, 254, 186, 119, 57,
  39, 154, 86, 121, 24, 151, 32, 236, 116, 59, 92, 193, 8, 122, 48, 147, 220, 163, 24, 192, 77, 158, 21, 5,
  80, 78, 170, 238, 214, 151, 57, 49, 149, 1, 58, 206, 88, 57, 189, 192, 104, 204, 88, 111, 245, 205, 250, 10,
  105, 137, 84, 186, 165, 42, 137, 227, 238, 144, 82, 77, 137, 39, 11, 80, 238, 138, 137, 125, 46, 211, 243, 142,
  137, 125, 22, 87, 244, 110, 137, 227, 158, 145, 8, 138, 121, 253, 32, 37, 60, 143, 121, 253, 32, 37, 58, 175,
  121, 211, 241, 180, 33, 106, 121, 243, 14, 14, 36, 136, 105, 7, 29, 234, 217, 138, 105, 179, 168, 97, 168, 151,
  89, 195, 118, 58, 237, 69, 249, 98, 63, 208, 195, 96, 121, 210, 81, 192, 53, 32, 237, 244, 186, 76, 193, 249,
  92, 193, 107, 132, 226, 242, 252, 112, 48, 173, 88, 9, 209, 235, 123, 29, 45, 89, 253, 136, 26, 186, 235, 104,
  253, 248, 157, 207, 237, 104, 111, 137, 38, 18, 20, 121, 211, 210, 106, 61, 207, 120, 65, 17, 154, 15, 207, 120,
  193, 39, 49, 6, 173, 120, 67, 45, 150, 50, 170, 120, 215, 176, 111, 143, 207, 120, 113, 208, 168, 74, 206, 120,
  163, 197, 88, 53, 212, 88, 125, 66, 41, 113, 98, 219, 160, 97, 213, 252, 5, 96, 32, 135, 121, 85, 226, 245,
  172, 18, 160, 206, 5, 228, 38, 197, 36, 170, 226, 200, 100, 41, 207, 101, 227, 72, 242, 92, 200, 195, 68, 238,
  183, 189, 220, 22, 151, 229, 30, 40, 131, 75, 73, 162, 34, 74, 132, 143, 211, 242, 175, 149, 14, 2, 95, 120,
  55, 145, 245, 124, 84, 33, 223, 146, 150, 237, 130, 248, 209, 142, 183, 214, 164, 154, 185, 140, 151, 93, 107, 23,
  207, 138, 215, 18, 207, 227, 243, 138, 151, 135, 252, 162, 183, 134, 182, 198, 207, 2, 99, 125, 18, 29, 123, 247,
  116, 198, 174, 58, 114, 41, 164, 145, 176, 30, 164, 210, 144, 144, 56, 131, 8, 162, 191, 146, 56, 131, 34, 121,
  187, 148, 120, 13, 119, 249, 157, 150, 247, 241, 1, 111, 156, 152, 183, 194, 29, 108, 169, 156, 87, 253, 70, 156,
  250, 156, 87, 125, 255, 198, 160, 154, 246, 22, 131, 153, 61, 151, 83, 92, 12, 129, 243, 152, 22, 150, 232, 248,
  142, 150, 55, 80, 140, 181, 179, 148, 55, 247, 1, 249, 160, 148, 54, 247, 1, 32, 242, 148, 118, 176, 232, 78,
  209, 149, 113, 33, 60, 192, 115, 140, 232, 2, 169, 136, 50, 134, 164, 26, 254, 217, 227, 242, 158, 143, 195, 114,
  12, 27, 32, 74, 109, 0, 223, 71, 200, 12, 172, 45, 91, 200, 91, 74, 68, 164, 112, 201, 139, 54, 36, 41,
  127, 73, 140, 135, 241, 44, 123, 73, 12, 74, 137, 48, 88, 73, 204, 44, 120, 41, 111, 203, 91, 44, 207, 100,
  120, 76, 91, 172, 87, 165, 149, 75, 138, 206, 249, 132, 33, 115, 118, 87, 58, 182, 41, 152, 164, 233, 177, 196,
  4, 29, 229, 161, 157, 132, 59, 206, 87, 89, 176, 83, 32, 76, 86, 83, 63, 207, 34, 30, 229, 4, 66, 32,
  50, 163, 86, 60, 134, 230, 179, 209, 58, 6, 102, 154, 91, 206, 251, 84, 58, 122, 120, 206, 155, 187, 91, 132,
  120, 205, 219, 158, 230, 75, 182, 75, 122, 144, 140, 202, 36, 200, 182, 4, 158, 250, 49, 203, 131, 242, 233, 171,
  33, 129, 135, 225, 225, 10, 78, 33, 49, 134, 112, 35, 0, 54, 113, 111, 122, 62, 159, 118, 215, 226, 223, 240,
  73, 23, 189, 222, 50, 77, 203, 10, 234, 158, 156, 108, 74, 235, 37, 129, 252, 121, 199, 43, 141, 242, 15, 86,
  198, 43, 141, 178, 19, 86, 197, 75, 254, 102, 188, 93, 197, 91, 31, 204, 4, 251, 65, 73, 53, 233, 170, 12,
  70, 180, 98, 148, 203, 14, 67, 83, 76, 69, 153, 241, 83, 167, 244, 56, 160, 113, 205, 155, 101, 216, 14, 69,
  76, 156, 37, 159, 19, 98, 204, 187, 73, 60, 254, 121, 204, 171, 231, 67, 13, 174, 73, 90, 195, 84, 117, 31,
  203, 134, 210, 94, 244, 46, 77, 148, 216, 83, 127, 163, 137, 215, 203, 226, 242, 216, 2, 147, 88, 250, 147, 219,
  78, 114, 29, 248, 170, 138, 71, 244, 73, 51, 179, 196, 168, 19, 222, 17, 157, 33, 90, 19, 215, 128, 114, 139,
  91, 18, 235, 25, 91, 227, 229, 176, 234, 73, 85, 116, 46, 112, 106, 113, 30, 112, 238, 48, 154, 140, 158, 232,
  24, 18, 103, 16, 145, 39, 223, 17, 103, 32, 214, 37, 147, 241, 174, 225, 78, 18, 30, 241, 174, 129, 130, 45,
  27, 241, 54, 171, 229, 224, 95, 209, 54, 123, 95, 80, 247, 112, 62, 186, 171, 217, 5, 224, 104, 174, 133, 5,
  196, 168, 240, 153, 213, 185, 68, 201, 137, 37, 137, 249, 70, 169, 249, 6, 207, 24, 77, 233, 228, 113, 207, 158,
  65, 73, 228, 233, 118, 11, 81, 228, 239, 118, 249, 157, 161, 25, 150, 62, 125, 205, 229, 153, 2, 147, 127, 201,
  151, 41, 231, 53, 125, 185, 111, 56, 93, 225, 74, 208, 169, 88, 119, 225, 199, 85, 201, 136, 219, 135, 4, 182,
  239, 136, 159, 90, 21, 73, 205, 136, 129, 62, 197, 164, 204, 120, 17, 251, 165, 3, 233, 120, 65, 137, 32, 26,
  13, 121, 195, 11, 143, 190, 12, 105, 233, 196, 125, 189, 42, 121, 209, 187, 167, 64, 76, 121, 49, 17, 32, 108,
  109, 121, 17, 48, 236, 13, 106, 121, 125, 90, 176, 132, 76, 121, 39, 239, 42, 53, 73, 121, 63, 243, 105, 236,
  75, 105, 157, 214, 7, 95, 110, 105, 229, 40, 205, 96, 139, 105, 65, 36, 0, 174, 170, 105, 121, 16, 28, 204,
  176, 73, 223, 189, 92, 40, 67, 153, 18, 19, 59, 57, 195, 104, 92, 41, 92, 61, 54, 243, 116, 89, 46, 15,
  91, 168, 36, 77, 35, 83, 41, 40, 37, 86, 244, 1, 135, 104, 34, 86, 124, 146, 217, 72, 34, 86, 124, 230,
  195, 25, 38, 115, 189, 193, 80, 249, 177, 22, 171, 175, 26, 103, 82, 159, 209, 136, 6, 98, 222, 51, 144, 206,
  235, 82, 222, 201, 25, 128, 253, 67, 226, 245, 203, 4, 17, 67, 222, 184, 35, 211, 180, 58, 222, 84, 27, 223,
  246, 59, 94, 161, 138, 85, 100, 58, 222, 167, 221, 120, 248, 67, 222, 64, 103, 214, 240, 75, 222, 64, 67, 221,
  187, 75, 222, 167, 45, 207, 111, 90, 94, 161, 207, 95, 182, 98, 218, 106, 227, 2, 237, 92, 210, 106, 62, 140,
  189, 80, 178, 196, 5, 138, 118, 113, 158, 196, 179, 34, 247, 11, 61, 236, 62, 191, 47, 52, 0, 96, 216, 107,
  82, 236, 146, 66, 7, 3, 124, 156, 218, 151, 126, 136, 0, 63, 219, 230, 168, 231, 1, 61, 47, 31, 63, 141,
  71, 41, 175, 169, 234, 8, 217, 29, 111, 117, 3, 202, 91, 29, 47, 14, 167, 78, 110, 29, 111, 180, 51, 68,
  87, 33, 173, 133, 55, 216, 73, 37, 45, 250, 97, 67, 67, 37, 45, 122, 31, 198, 230, 29, 173, 150, 159, 90,
  191, 26, 103, 72, 240, 216, 203, 41, 47, 188, 166, 183, 188, 41, 175, 149, 69, 184, 19, 37, 175, 158, 69, 124,
  75, 45, 47, 15, 2, 116, 134, 53, 47, 15, 72, 17, 187, 61, 239, 187, 79, 174, 234, 62, 235, 42, 50, 78,
  6, 60, 91, 236, 168, 14, 101, 56, 79, 236, 187, 124, 33, 167, 238, 78, 155, 223, 242, 118, 135, 13, 88, 235,
  228, 128, 159, 121, 177, 48, 198, 56, 203, 228, 132, 128, 245, 56, 164, 34, 77, 88, 160, 239, 92, 99, 245, 121,
  2, 101, 40, 37, 158, 28, 180, 160, 171, 101, 142, 75, 63, 10, 41, 102, 238, 221, 255, 150, 49, 230, 133, 156,
  143, 217, 177, 230, 133, 172, 204, 208, 174, 230, 229, 71, 7, 71, 213, 229, 221, 112, 70, 37, 251, 34, 92, 171,
  13, 91, 14, 0, 115, 18, 119, 101, 156, 228, 242, 32, 112, 73, 158, 212, 242, 224, 52, 62, 8, 217, 98, 21,
  173, 173, 242, 37, 77, 12, 130, 210, 168, 229, 141, 132, 28, 34, 181, 229, 85, 210, 155, 193, 177, 229, 205, 213,
  91, 144, 54, 230, 253, 144, 42, 158, 183, 230, 85, 49, 242, 168, 190, 231, 141, 97, 179, 70, 52, 168, 61, 40,
  56, 249, 32, 169, 117, 245, 103, 29, 186, 168, 213, 130, 83, 222, 96, 166, 164, 3, 30, 252, 134, 37, 66, 23,
  74, 245, 216, 216, 211, 99, 250, 91, 142, 225, 234, 8, 243, 145, 100, 71, 234, 208, 107, 3, 109, 61, 249, 208,
  67, 126, 65, 116, 24, 161, 119, 187, 21, 85, 8, 77, 114, 108, 92, 178, 24, 153, 176, 47, 57, 47, 137, 113,
  116, 80, 249, 40, 153, 185, 44, 231, 60, 232, 136, 113, 196, 163, 8, 185, 72, 227, 182, 49, 85, 65, 157, 94,
  105, 172, 17, 133, 116, 108, 22, 150, 137, 5, 149, 148, 2, 12, 20, 4, 0, 28, 190, 130, 99, 5, 32, 57,
  123, 45, 37, 196, 50, 125, 184, 201, 86, 106, 105, 83, 65, 168, 18, 79, 121, 199, 160, 129, 28, 72, 121, 159,
  66, 8, 179, 75, 121, 159, 138, 152, 24, 108, 105, 219, 171, 187, 173, 119, 73, 15, 170, 232, 133, 100, 201, 150,
  48, 239, 92, 134, 137, 48, 77, 30, 31, 57, 119, 116, 122, 190, 46, 231, 51, 88, 221, 170, 160, 173, 38, 0,
  32, 3, 231, 123, 250, 62, 99, 108, 158, 203, 101, 33, 103, 108, 229, 193, 242, 25, 233, 170, 19, 173, 51, 33,
  239, 73, 139, 57, 115, 33, 49, 59, 2, 89, 110, 33, 113, 134, 24, 150, 22, 34, 47, 159, 24, 131, 203, 255,
  224, 230, 254, 154, 15, 4, 150, 38, 111, 177, 218, 232, 146, 38, 53, 165, 42, 68, 152, 147, 43, 201, 124, 0,
  150, 60, 137, 226, 114, 0, 64, 189, 106, 197, 112, 20, 29, 103, 173, 20, 85, 67, 27, 135, 57, 254, 149, 57,
  237, 175, 102, 162, 158, 57, 109, 66, 93, 239, 118, 53, 173, 207, 62, 151, 18, 53, 173, 207, 234, 253, 176, 53,
  237, 100, 29, 173, 96, 62, 43, 93, 91, 93, 83, 40, 27, 166, 24, 5, 19, 48, 17, 166, 74, 202, 141, 4,
  47, 15, 231, 51, 92, 0, 126, 15, 235, 84, 68, 165, 85, 48, 85, 30, 45, 113, 2, 16, 13, 37, 49, 243,
  26, 45, 84, 211, 53, 177, 121, 141, 179, 37, 42, 47, 188, 141, 167, 176, 184, 155, 63, 194, 10, 55, 0, 78,
  170, 87, 130, 209, 44, 97, 105, 142, 216, 229, 148, 162, 147, 7, 55, 134, 196, 154, 19, 120, 252, 93, 8, 149,
  135, 118, 42, 237, 164, 88, 57, 142, 131, 157, 248, 96, 44, 212, 2, 150, 240, 26, 194, 3, 202, 34, 53, 109,
  110, 146, 75, 182, 49, 239, 83, 250, 224, 217, 45, 111, 42, 51, 185, 149, 41, 111, 111, 7, 183, 2, 45, 47,
  142, 166, 170, 8, 49, 109, 220, 177, 171, 80, 61, 109, 92, 138, 42, 150, 62, 107, 97, 209, 57, 33, 71, 25,
  122, 8, 141, 94, 64, 145, 171, 178, 179, 229, 38, 31, 118, 175, 203, 101, 12, 4, 240, 120, 78, 119, 241, 76,
  196, 176, 147, 33, 152, 76, 10, 97, 245, 170, 93, 68, 122, 62, 1, 74, 102, 68, 154, 176, 230, 157, 74, 72,
  204, 144, 229, 220, 89, 72, 28, 45, 245, 205, 114, 72, 252, 89, 77, 209, 93, 72, 140, 195, 41, 93, 88, 73,
  92, 93, 227, 146, 97, 203, 27, 141, 242, 13, 88, 204, 107, 33, 238, 32, 126, 205, 27, 187, 132, 105, 173, 76,
  59, 207, 61, 240, 46, 110, 54, 104, 176, 98, 61, 150, 246, 165, 49, 0, 50, 15, 247, 37, 183, 218, 49, 243,
  37, 196, 97, 60, 81, 84, 155, 112, 152, 50, 72, 83, 235, 243, 133, 230, 97, 81, 187, 222, 250, 68, 84, 81,
  11, 15, 75, 3, 240, 79, 136, 18, 29, 54, 47, 208, 68, 183, 44, 209, 22, 209, 215, 217, 245, 11, 78, 227,
  151, 34, 236, 49, 207, 147, 65, 108, 4, 43, 209, 180, 198, 181, 111, 11, 202, 150, 167, 75, 172, 237, 67, 231,
  223, 172, 156, 115, 195, 56, 229, 74, 239, 133, 190, 87, 175, 221, 175, 195, 190, 198, 161, 148, 92, 222, 75, 183,
  214, 74, 27, 187, 71, 170, 123, 9, 110, 91, 201, 171, 251, 6, 194, 121, 75, 76, 157, 100, 86, 126, 76, 220,
  205, 253, 237, 79, 77, 204, 35, 77, 142, 79, 205, 27, 246, 106, 206, 94, 205, 202, 73, 244, 204, 89, 78, 155,
  86, 0, 69, 110, 207, 187, 168, 106, 125, 73, 207, 187, 136, 148, 84, 87, 207, 91, 227, 134, 195, 170, 207, 41,
  155, 60, 135, 60, 203, 165, 197, 241, 120, 20, 203, 131, 41, 32, 95, 54, 209, 151, 229, 111, 10, 69, 68, 11,
  107, 108, 8, 115, 164, 33, 198, 67, 24, 195, 4, 164, 95, 50, 244, 71, 87, 29, 107, 252, 106, 198, 58, 185,
  147, 184, 98, 201, 251, 203, 217, 196, 93, 72, 108, 76, 237, 173, 101, 198, 155, 106, 199, 77, 100, 69, 59, 70,
  236, 155, 72, 69, 219, 158, 15, 154, 121, 197, 251, 148, 36, 163, 96, 197, 251, 180, 109, 70, 102, 196, 59, 76,
  126, 166, 85, 196, 251, 50, 70, 239, 72, 68, 203, 99, 86, 196, 81, 70, 171, 220, 131, 70, 89, 71, 187, 42,
  165, 162, 193, 197, 23, 59, 234, 195, 13, 200, 147, 152, 207, 105, 3, 197, 226, 170, 48, 31, 192, 120, 187, 203,
  18, 56, 196, 82, 90, 220, 125, 4, 36, 19, 48, 141, 164, 149, 47, 54, 177, 214, 131, 142, 20, 83, 212, 0,
  222, 134, 53, 246, 227, 215, 220, 138, 150, 1, 206, 248, 226, 142, 119, 21, 242, 213, 210, 144, 119, 133, 93, 113,
  203, 144, 23, 212, 192, 8, 169, 144, 23, 84, 88, 228, 170, 146, 23, 188, 76, 180, 220, 150, 215, 239, 104, 153,
  248, 150, 214, 175, 217, 173, 203, 158, 151, 46, 1, 92, 167, 162, 150, 46, 186, 53, 207, 162, 22, 211, 23, 185,
  36, 161, 22, 147, 168, 206, 35, 220, 12, 211, 93, 213, 227, 65, 191, 191, 25, 212, 128, 42, 158, 102, 7, 224,
  94, 19, 16, 245, 42, 48, 220, 212, 226, 142, 167, 0, 93, 44, 136, 157, 5, 8, 156, 91, 2, 160, 253, 69,
  111, 74, 55, 81, 34, 61, 175, 49, 238, 126, 192, 49, 111, 217, 27, 16, 216, 41, 175, 193, 184, 248, 177, 37,
  111, 141, 59, 78, 213, 26, 101, 108, 231, 15, 130, 4, 24, 38, 172, 99, 133, 133, 142, 150, 151, 203, 16, 68,
  135, 21, 214, 120, 126, 154, 196, 67, 200, 222, 95, 42, 132, 213, 88, 139, 5, 0, 204, 170, 13, 13, 31, 32,
  175, 248, 117, 220, 156, 151, 179, 231, 109, 252, 131, 150, 53, 119, 142, 193, 142, 152, 182, 128, 232, 8, 200, 156,
  119, 204, 165, 18, 198, 156, 216, 88, 188, 114, 188, 158, 23, 199, 157, 104, 214, 160, 119, 50, 187, 120, 145, 162,
  55, 238, 105, 4, 88, 163, 150, 61, 207, 210, 170, 159, 17, 2, 205, 248, 16, 160, 10, 147, 29, 138, 42, 98,
  126, 215, 229, 16, 230, 234, 198, 153, 142, 9, 186, 139, 141, 157, 213, 48, 154, 42, 59, 40, 135, 57, 88, 202,
  131, 151, 192, 49, 144, 73, 102, 103, 149, 45, 92, 201, 3, 1, 48, 79, 38, 203, 131, 17, 179, 240, 159, 83,
  201, 114, 201, 187, 152, 120, 103, 107, 180, 247, 152, 56, 210, 157, 100, 213, 152, 216, 190, 131, 154, 187, 152, 24,
  86, 50, 78, 209, 150, 24, 150, 232, 159, 180, 148, 56, 130, 186, 136, 52, 149, 20, 175, 54, 224, 3, 138, 237,
  96, 232, 5, 40, 98, 78, 219, 203, 23, 218, 201, 9, 5, 240, 57, 14, 201, 3, 245, 222, 125, 154, 72, 102,
  231, 87, 98, 26, 199, 67, 102, 107, 50, 124, 74, 19, 42, 224, 137, 154, 184, 126, 187, 219, 158, 146, 183, 190,
  118, 224, 163, 142, 55, 197, 46, 244, 242, 140, 54, 107, 144, 210, 143, 140, 54, 69, 80, 51, 149, 138, 118, 65,
  47, 7, 162, 136, 246, 191, 167, 130, 240, 136, 54, 193, 164, 86, 255, 136, 182, 89, 233, 128, 182, 134, 22, 145,
  98, 192, 190, 134, 214, 169, 62, 220, 146, 136, 54, 174, 153, 211, 99, 135, 181, 236, 176, 211, 155, 129, 175, 94,
  105, 92, 110, 188, 11, 200, 46, 101, 34, 60, 74, 131, 29, 128, 98, 82, 99, 146, 181, 37, 114, 122, 192, 33,
  249, 121, 181, 49, 79, 227, 41, 84, 146, 166, 89, 177, 143, 144, 20, 171, 208, 229, 59, 20, 19, 43, 172, 93,
  252, 52, 145, 135, 50, 6, 211, 176, 144, 7, 123, 249, 115, 60, 147, 135, 144, 25, 176, 0, 220, 218, 254, 81,
  22, 61, 113, 111, 103, 42, 252, 57, 113, 239, 57, 138, 12, 49, 113, 239, 141, 96, 18, 46, 107, 220, 89, 157,
  251, 76, 30, 251, 51, 127, 86, 252, 16, 60, 162, 77, 171, 156, 96, 233, 224, 127, 213, 196, 160, 147, 7, 202,
  194, 112, 152, 19, 252, 153, 2, 156, 146, 147, 193, 98, 37, 128, 152, 255, 43, 121, 86, 108, 74, 30, 49, 174,
  64, 120, 128, 4, 1, 201, 16, 101, 94, 182, 151, 221, 25, 186, 227, 186, 48, 240, 101, 50, 68, 236, 125, 155,
  77, 136, 70, 19, 228, 168, 12, 156, 72, 131, 153, 165, 94, 122, 137, 21, 253, 87, 121, 124, 136, 21, 159, 121,
  78, 70, 200, 67, 25, 161, 33, 146, 71, 102, 231, 44, 115, 166, 73, 131, 230, 248, 84, 0, 111, 77, 255, 6,
  220, 154, 152, 15, 26, 72, 210, 150, 120, 250, 104, 37, 209, 150, 56, 67, 203, 30, 172, 150, 56, 239, 230, 10,
  79, 139, 212, 202, 27, 186, 2, 141, 17, 250, 80, 219, 170, 154, 52, 79, 89, 75, 195, 158, 55, 3, 25, 201,
  191, 160, 55, 64, 154, 156, 182, 160, 22, 94, 47, 106, 243, 162, 150, 46, 196, 48, 219, 162, 22, 66, 90, 220,
  179, 164, 86, 11, 240, 101, 1, 157, 20, 147, 168, 9, 4, 0, 12, 66, 246, 180, 242, 82, 78, 159, 209, 244,
  8, 44, 96, 10, 227, 204, 57, 139, 96, 138, 125, 160, 2, 208, 24, 237, 54, 40, 110, 199, 139, 227, 213, 185,
  111, 73, 140, 163, 169, 109, 72, 73, 28, 77, 180, 107, 65, 72, 188, 30, 245, 210, 93, 199, 155, 154, 76, 4,
  66, 69, 187, 158, 158, 195, 85, 69, 59, 57, 190, 66, 62, 63, 234, 19, 138, 112, 0, 148, 120, 6, 221, 85,
  41, 128, 148, 167, 237, 236, 1, 38, 232, 128, 254, 160, 27, 8, 24, 107, 228, 255, 0, 170, 4, 100, 18, 32,
  58, 199, 177, 86, 7, 142, 29, 113, 167, 221, 101, 74, 208, 73, 215, 94, 78, 105, 77, 10, 33, 153, 97, 102,
  75, 123, 254, 41, 203, 68, 72, 75, 23, 30, 236, 127, 200, 11, 146, 167, 16, 118, 198, 107, 94, 117, 176, 101,
  198, 27, 108, 107, 232, 121, 70, 11, 62, 255, 68, 84, 69, 11, 62, 255, 205, 81, 69, 123, 67, 69, 101, 88,
  69, 219, 56, 40, 142, 87, 69, 123, 175, 231, 236, 116, 68, 27, 237, 28, 196, 115, 69, 139, 3, 4, 68, 121,
  69, 251, 136, 79, 238, 91, 71, 75, 119, 216, 9, 126, 73, 171, 229, 169, 230, 188, 71, 122, 43, 106, 252, 27,
  228, 53, 104, 181, 111, 8, 22, 131, 206, 36, 168, 136, 153, 211, 229, 239, 117, 249, 66, 37, 177, 234, 63, 140,
  137, 112, 105, 208, 28, 229, 70, 135, 177, 162, 79, 167, 0, 106, 105, 208, 92, 154, 10, 237, 85, 201, 219, 231,
  136, 8, 129, 105, 12, 93, 8, 13, 198, 82, 70, 244, 78, 10, 130, 77, 219, 120, 177, 114, 226, 138, 78, 101,
  87, 18, 231, 238, 166, 34, 26, 18, 119, 30, 217, 223, 212, 17, 127, 138, 81, 18, 159, 17, 3, 229, 144, 33,
  92, 241, 34, 30, 6, 74, 17, 241, 146, 182, 245, 22, 18, 241, 242, 144, 159, 182, 239, 144, 114, 178, 72, 167,
  71, 176, 113, 34, 62, 191, 140, 242, 212, 216, 121, 74, 74, 142, 125, 152, 28, 122, 69, 144, 45, 125, 52, 62,
  12, 111, 129, 118, 62, 114, 138, 136, 12, 18, 133, 250, 9
};

const unsigned sotto_tts_micro_len = 7974;
const unsigned char sotto_tts_micro[] = {
  83, 84, 84, 83, 1, 0, 32, 0, 64, 0, 12, 0, 24, 0, 2, 0, 2, 0, 5, 0, 1, 0, 28, 0,
  50, 0, 0, 0, 254, 30, 0, 0, 75, 250, 12, 60, 255, 127, 12, 236, 9, 26, 17, 254, 14, 187, 29, 31,
  8, 12, 3, 41, 55, 225, 231, 120, 199, 153, 59, 19, 30, 7, 239, 14, 1, 248, 245, 249, 4, 22, 53, 236,
  221, 49, 205, 66, 253, 34, 25, 60, 4, 211, 250, 223, 232, 20, 203, 28, 252, 21, 37, 49, 5, 246, 25, 249,
  188, 30, 204, 52, 248, 34, 22, 54, 25, 217, 5, 238, 197, 27, 195, 49, 7, 30, 26, 54, 30, 225, 10, 245,
  177, 51, 194, 46, 248, 7, 34, 51, 249, 220, 32, 2, 216, 33, 206, 45, 250, 22, 35, 62, 255, 234, 18, 238,
  228, 250, 233, 247, 27, 0, 4, 248, 14, 1, 252, 249, 11, 255, 24, 24, 3, 239, 46, 248, 243, 16, 250, 36,
  18, 236, 30, 22, 1, 14, 24, 252, 243, 6, 8, 6, 5, 231, 24, 248, 1, 3, 7, 0, 242, 246, 7, 253,
  3, 1, 6, 24, 23, 255, 184, 34, 47, 1, 230, 28, 237, 2, 235, 1, 6, 251, 208, 245, 23, 255, 253, 46,
  22, 2, 3, 13, 242, 246, 231, 42, 25, 18, 236, 244, 250, 1, 232, 241, 233, 240, 249, 15, 11, 18, 0, 19,
  254, 14, 14, 25, 11, 202, 209, 45, 27, 9, 243, 8, 204, 12, 240, 254, 5, 201, 227, 0, 20, 8, 249, 27,
  31, 0, 46, 1, 1, 253, 219, 50, 13, 254, 249, 215, 8, 249, 227, 6, 237, 246, 253, 2, 0, 8, 254, 17,
  12, 4, 4, 18, 248, 234, 186, 16, 198, 246, 239, 5, 236, 255, 248, 4, 234, 252, 214, 241, 233, 253, 248, 22,
  9, 12, 230, 7, 1, 242, 203, 20, 236, 13, 224, 44, 253, 7, 208, 244, 249, 238, 242, 249, 253, 255, 24, 49,
  2, 26, 8, 248, 245, 250, 211, 44, 191, 18, 223, 254, 230, 17, 220, 223, 240, 251, 233, 22, 217, 13, 236, 7,
  2, 24, 4, 10, 190, 171, 2, 18, 190, 7, 234, 207, 239, 22, 230, 2, 185, 177, 4, 242, 194, 2, 244, 229,
  5, 236, 38, 49, 209, 241, 228, 1, 245, 221, 4, 225, 241, 224, 5, 231, 215, 40, 248, 236, 31, 234, 14, 34,
  7, 225, 1, 215, 206, 34, 22, 3, 24, 247, 15, 10, 248, 233, 5, 220, 10, 27, 8, 242, 49, 246, 15, 17,
  0, 230, 9, 245, 23, 53, 228, 248, 253, 227, 231, 12, 224, 247, 251, 229, 9, 48, 10, 230, 225, 30, 3, 255,
  214, 234, 242, 16, 24, 40, 222, 223, 253, 244, 33, 40, 235, 4, 252, 205, 211, 201, 38, 222, 6, 15, 28, 248,
  9, 250, 10, 246, 6, 240, 10, 230, 9, 49, 255, 235, 232, 17, 254, 26, 232, 244, 7, 23, 18, 217, 252, 245,
  250, 16, 245, 231, 0, 2, 236, 15, 11, 247, 25, 36, 233, 35, 28, 27, 1, 9, 6, 229, 251, 14, 242, 35,
  243, 234, 2, 192, 18, 221, 44, 8, 20, 253, 1, 252, 244, 240, 7, 228, 12, 231, 31, 244, 10, 243, 245, 238,
  1, 239, 4, 234, 29, 227, 12, 240, 15, 234, 230, 230, 9, 236, 10, 250, 8, 251, 30, 242, 250, 240, 228, 236,
  13, 223, 226, 2, 17, 2, 36, 249, 245, 220, 214, 242, 20, 242, 248, 15, 20, 17, 23, 223, 1, 229, 190, 233,
  243, 223, 255, 36, 8, 33, 30, 226, 251, 234, 212, 255, 247, 231, 15, 219, 9, 6, 218, 227, 12, 224, 19, 245,
  254, 242, 4, 33, 40, 41, 9, 229, 22, 5, 197, 12, 249, 240, 18, 255, 48, 8, 22, 243, 23, 254, 235, 9,
  221, 241, 42, 251, 23, 26, 243, 241, 12, 253, 252, 255, 179, 208, 14, 0, 45, 247, 252, 225, 31, 10, 64, 17,
  3, 236, 35, 6, 19, 23, 6, 246, 0, 250, 235, 254, 247, 239, 31, 243, 17, 15, 10, 245, 13, 3, 236, 239,
  228, 254, 9, 212, 44, 35, 24, 231, 1, 29, 234, 237, 187, 249, 13, 240, 20, 37, 12, 215, 249, 47, 220, 208,
  241, 239, 23, 251, 12, 5, 14, 236, 11, 246, 234, 240, 243, 250, 25, 242, 30, 245, 12, 233, 15, 254, 249, 228,
  14, 6, 234, 1, 225, 234, 40, 26, 207, 242, 248, 235, 18, 254, 230, 0, 14, 244, 19, 210, 250, 230, 9, 1,
  5, 7, 16, 240, 255, 3, 223, 23, 23, 18, 25, 235, 14, 236, 227, 198, 40, 27, 17, 251, 235, 32, 0, 48,
  29, 243, 20, 254, 225, 20, 235, 19, 252, 10, 49, 2, 191, 226, 194, 59, 19, 18, 240, 73, 221, 252, 67, 223,
  246, 46, 249, 43, 219, 8, 0, 202, 32, 236, 243, 22, 241, 12, 206, 5, 21, 46, 14, 10, 239, 237, 8, 57,
  229, 199, 247, 2, 21, 72, 4, 247, 216, 36, 216, 26, 7, 223, 63, 30, 205, 250, 4, 244, 205, 250, 227, 32,
  244, 240, 254, 242, 9, 248, 243, 5, 243, 1, 6, 29, 242, 30, 8, 6, 231, 229, 213, 26, 24, 21, 23, 5,
  230, 223, 211, 240, 239, 233, 25, 187, 22, 6, 81, 184, 239, 213, 16, 40, 21, 99, 1, 229, 254, 208, 222, 195,
  246, 7, 29, 253, 21, 23, 62, 188, 8, 251, 54, 217, 46, 238, 222, 0, 252, 7, 35, 251, 25, 216, 16, 252,
  247, 251, 248, 43, 241, 55, 227, 191, 190, 86, 225, 246, 207, 25, 227, 55, 244, 21, 9, 225, 14, 252, 250, 255,
  2, 24, 231, 236, 234, 19, 227, 254, 235, 243, 227, 28, 28, 228, 235, 250, 235, 239, 1, 228, 244, 8, 247, 19,
  240, 17, 222, 251, 239, 99, 233, 16, 254, 34, 25, 12, 255, 215, 15, 241, 245, 239, 17, 19, 48, 8, 40, 238,
  232, 3, 239, 0, 20, 129, 216, 251, 254, 253, 219, 221, 238, 92, 250, 207, 236, 215, 254, 243, 0, 7, 27, 242,
  194, 255, 204, 194, 7, 252, 6, 53, 9, 237, 205, 231, 221, 9, 37, 37, 18, 62, 177, 10, 240, 47, 253, 240,
  65, 245, 80, 247, 18, 255, 50, 237, 13, 224, 229, 243, 245, 227, 197, 37, 2, 242, 230, 247, 20, 1, 228, 253,
  227, 23, 28, 205, 43, 228, 219, 7, 7, 191, 231, 21, 231, 31, 8, 238, 11, 0, 21, 0, 220, 255, 221, 255,
  41, 0, 240, 255, 243, 255, 182, 255, 44, 0, 29, 0, 250, 255, 25, 0, 61, 0, 11, 0, 36, 0, 234, 255,
  8, 0, 252, 255, 1, 0, 253, 255, 102, 0, 9, 0, 238, 255, 252, 255, 102, 1, 67, 60, 252, 246, 49, 241,
  27, 251, 240, 31, 129, 2, 253, 251, 7, 83, 250, 8, 32, 195, 56, 5, 251, 221, 235, 228, 235, 16, 254, 95,
  169, 152, 245, 243, 221, 211, 205, 1, 252, 40, 187, 248, 255, 254, 239, 74, 237, 2, 16, 205, 222, 250, 5, 36,
  54, 19, 24, 255, 250, 219, 49, 6, 29, 20, 240, 245, 220, 1, 8, 52, 183, 5, 247, 228, 91, 247, 10, 228,
  238, 33, 225, 23, 6, 6, 242, 237, 56, 253, 238, 116, 228, 251, 3, 245, 174, 203, 15, 4, 28, 60, 58, 251,
  3, 7, 9, 226, 227, 254, 239, 16, 116, 23, 254, 0, 188, 59, 14, 3, 2, 229, 81, 223, 235, 255, 7, 0,
  9, 0, 208, 255, 39, 0, 0, 0, 20, 0, 5, 0, 248, 255, 9, 0, 0, 0, 255, 255, 249, 255, 0, 0,
  14, 0, 12, 0, 8, 0, 252, 255, 14, 0, 8, 0, 37, 0, 249, 255, 229, 255, 232, 255, 179, 58, 43, 60,
  98, 73, 103, 64, 104, 68, 99, 110, 103, 115, 101, 108, 87, 127, 126, 109, 123, 87, 67, 92, 97, 87, 102, 105,
  53, 76, 27, 60, 183, 17, 17, 10, 237, 5, 250, 10, 9, 29, 6, 248, 252, 10, 9, 3, 255, 75, 215, 31,
  235, 2, 64, 219, 227, 242, 25, 244, 26, 206, 1, 38, 1, 38, 16, 253, 220, 4, 191, 218, 225, 5, 1, 38,
  17, 249, 237, 28, 51, 246, 200, 233, 194, 203, 10, 3, 201, 77, 15, 27, 4, 175, 26, 247, 233, 223, 233, 22,
  7, 12, 252, 70, 20, 12, 1, 14, 245, 245, 17, 15, 9, 212, 223, 58, 246, 238, 181, 6, 254, 57, 251, 2,
  241, 22, 233, 24, 39, 18, 235, 252, 241, 202, 9, 238, 243, 16, 7, 10, 181, 220, 232, 141, 27, 255, 245, 245,
  0, 16, 234, 15, 222, 33, 25, 45, 18, 186, 246, 181, 218, 240, 7, 241, 40, 154, 211, 21, 236, 2, 45, 226,
  41, 240, 20, 68, 16, 86, 12, 78, 38, 233, 228, 197, 42, 241, 39, 228, 22, 218, 240, 6, 213, 212, 211, 210,
  9, 20, 246, 241, 19, 241, 241, 249, 239, 12, 9, 208, 237, 19, 32, 16, 19, 193, 21, 24, 70, 5, 231, 7,
  37, 252, 251, 230, 225, 3, 201, 237, 235, 6, 253, 247, 50, 241, 241, 9, 11, 16, 223, 246, 255, 39, 240, 204,
  248, 208, 21, 224, 14, 211, 25, 247, 213, 240, 186, 28, 3, 33, 217, 5, 49, 239, 38, 47, 252, 253, 28, 13,
  226, 215, 5, 247, 52, 216, 232, 242, 215, 232, 42, 206, 244, 242, 230, 3, 206, 179, 244, 7, 17, 20, 5, 18,
  234, 0, 52, 75, 8, 34, 175, 46, 19, 250, 226, 232, 203, 242, 52, 67, 229, 215, 209, 15, 215, 12, 62, 253,
  234, 35, 11, 238, 204, 47, 20, 9, 86, 223, 198, 203, 70, 232, 24, 251, 0, 25, 176, 254, 146, 245, 203, 239,
  85, 227, 253, 231, 5, 100, 241, 233, 7, 28, 10, 231, 252, 237, 252, 243, 3, 211, 242, 19, 240, 43, 18, 201,
  248, 18, 251, 251, 6, 22, 85, 4, 25, 254, 21, 145, 230, 3, 250, 47, 74, 46, 40, 17, 5, 27, 7, 26,
  56, 247, 102, 250, 253, 22, 0, 32, 251, 6, 15, 226, 27, 219, 1, 1, 15, 47, 49, 253, 243, 13, 208, 13,
  18, 245, 233, 8, 23, 20, 63, 234, 244, 248, 252, 4, 223, 249, 3, 217, 231, 227, 226, 17, 33, 58, 204, 3,
  34, 20, 45, 59, 3, 247, 57, 25, 255, 234, 203, 244, 1, 13, 246, 201, 42, 220, 233, 254, 200, 248, 18, 12,
  83, 202, 18, 45, 254, 38, 236, 255, 40, 218, 4, 222, 7, 52, 149, 108, 8, 52, 25, 4, 23, 7, 212, 208,
  12, 38, 44, 8, 7, 4, 230, 214, 2, 252, 14, 236, 244, 52, 248, 0, 235, 255, 203, 254, 26, 78, 188, 34,
  255, 40, 237, 28, 219, 233, 59, 20, 36, 3, 219, 212, 253, 224, 22, 226, 22, 7, 221, 4, 246, 37, 6, 1,
  24, 202, 53, 244, 33, 230, 9, 35, 241, 10, 18, 254, 224, 96, 240, 37, 251, 218, 249, 6, 22, 226, 16, 62,
  44, 7, 234, 47, 25, 253, 244, 4, 246, 255, 206, 17, 207, 4, 10, 6, 16, 23, 4, 9, 200, 18, 233, 9,
  233, 37, 52, 220, 34, 47, 32, 31, 41, 169, 26, 222, 175, 236, 36, 225, 227, 28, 240, 253, 44, 40, 252, 38,
  240, 81, 246, 127, 212, 255, 246, 255, 171, 255, 52, 0, 97, 0, 136, 255, 118, 255, 18, 0, 148, 255, 184, 255,
  199, 255, 124, 255, 244, 255, 22, 0, 152, 0, 192, 255, 55, 0, 91, 255, 221, 255, 0, 0, 239, 254, 24, 255,
  23, 0, 150, 255, 155, 118, 83, 60, 8, 201, 32, 46, 38, 208, 243, 246, 29, 245, 227, 240, 17, 46, 6, 5,
  9, 250, 246, 224, 232, 249, 244, 225, 235, 245, 4, 2, 204, 209, 51, 23, 11, 243, 30, 8, 43, 231, 255, 240,
  26, 57, 238, 25, 182, 19, 234, 227, 6, 2, 255, 2, 253, 231, 227, 216, 248, 15, 0, 224, 6, 4, 40, 239,
  39, 68, 23, 11, 60, 249, 225, 240, 17, 240, 7, 11, 249, 247, 102, 11, 234, 22, 254, 1, 224, 251, 190, 50,
  10, 3, 16, 245, 20, 7, 236, 22, 234, 3, 254, 47, 209, 203, 13, 249, 4, 6, 35, 25, 13, 3, 14, 21,
  224, 214, 0, 5, 91, 38, 245, 31, 23, 31, 239, 236, 107, 50, 242, 249, 6, 242, 9, 17, 51, 224, 249, 9,
  239, 19, 247, 254, 220, 255, 239, 22, 193, 7, 236, 240, 246, 200, 197, 242, 20, 6, 212, 26, 213, 17, 2, 0,
  233, 213, 11, 47, 0, 250, 12, 251, 20, 242, 3, 204, 36, 219, 8, 1, 18, 246, 43, 10, 71, 23, 10, 254,
  245, 65, 249, 13, 5, 18, 231, 29, 16, 27, 2, 211, 227, 227, 24, 251, 19, 1, 4, 8, 237, 241, 37, 6,
  77, 219, 5, 242, 233, 1, 0, 3, 65, 247, 23, 3, 8, 10, 185, 16, 12, 19, 0, 15, 52, 231, 22, 214,
  15, 39, 19, 18, 8, 227, 205, 13, 13, 47, 17, 250, 20, 47, 32, 33, 11, 248, 242, 231, 16, 232, 30, 32,
  27, 228, 222, 236, 3, 255, 27, 220, 6, 4, 234, 29, 7, 255, 238, 12, 233, 246, 245, 9, 201, 230, 243, 11,
  228, 252, 243, 254, 129, 53, 253, 52, 32, 233, 25, 250, 9, 20, 13, 247, 12, 0, 246, 246, 240, 191, 245, 213,
  21, 30, 18, 254, 241, 14, 234, 255, 10, 237, 237, 5, 2, 249, 178, 25, 2, 232, 2, 243, 62, 11, 10, 222,
  243, 239, 215, 10, 18, 21, 232, 244, 223, 18, 249, 11, 6, 249, 59, 231, 0, 2, 0, 235, 221, 231, 231, 6,
  244, 218, 20, 253, 216, 8, 245, 9, 224, 228, 19, 45, 8, 218, 6, 235, 4, 3, 1, 4, 231, 9, 19, 10,
  231, 211, 240, 246, 217, 245, 239, 236, 245, 214, 26, 250, 18, 49, 14, 14, 235, 221, 240, 6, 255, 231, 19, 236,
  254, 227, 247, 247, 201, 31, 238, 3, 232, 0, 7, 249, 223, 3, 5, 11, 1, 209, 3, 252, 242, 243, 11, 239,
  6, 7, 250, 230, 94, 8, 2, 2, 228, 29, 244, 246, 252, 28, 184, 251, 22, 19, 1, 253, 245, 231, 215, 249,
  240, 3, 1, 50, 16, 215, 4, 237, 5, 204, 231, 253, 245, 36, 61, 247, 249, 232, 7, 232, 233, 7, 15, 19,
  27, 248, 4, 231, 233, 45, 56, 248, 233, 1, 8, 250, 17, 15, 206, 1, 220, 9, 2, 0, 188, 252, 225, 255,
  227, 238, 245, 246, 194, 235, 64, 54, 255, 224, 8, 9, 13, 58, 193, 242, 0, 255, 242, 228, 224, 1, 223, 242,
  250, 223, 8, 6, 245, 7, 50, 203, 230, 239, 242, 222, 24, 245, 11, 204, 228, 9, 14, 3, 6, 212, 246, 10,
  215, 14, 6, 6, 18, 12, 215, 8, 227, 37, 12, 241, 13, 209, 11, 237, 6, 6, 254, 203, 10, 30, 12, 5,
  35, 21, 240, 214, 16, 233, 239, 190, 4, 0, 227, 255, 27, 0, 213, 255, 39, 0, 12, 0, 229, 255, 218, 255,
  31, 0, 14, 0, 246, 255, 22, 0, 222, 255, 61, 0, 48, 0, 83, 0, 250, 255, 220, 255, 4, 0, 246, 255,
  229, 255, 39, 0, 21, 0, 240, 255, 209, 131, 20, 59, 71, 120, 127, 115, 94, 88, 82, 102, 99, 114, 53, 126,
  70, 50, 59, 62, 50, 89, 81, 92, 116, 96, 92, 106, 95, 19, 56, 60, 6, 5, 32, 178, 246, 28, 24, 67,
  241, 250, 252, 254, 32, 56, 7, 3, 233, 220, 87, 20, 242, 238, 8, 54, 252, 49, 13, 214, 10, 244, 2, 252,
  7, 170, 241, 249, 250, 249, 63, 247, 252, 6, 202, 36, 254, 7, 17, 146, 50, 254, 1, 10, 207, 90, 18, 4,
  254, 187, 192, 6, 243, 195, 208, 186, 4, 2, 198, 79, 238, 38, 27, 251, 189, 96, 217, 16, 1, 86, 192, 3,
  250, 252, 46, 43, 55, 7, 11, 59, 23, 193, 0, 250, 228, 129, 238, 0, 49, 15, 76, 16, 4, 8, 165, 46,
  8, 255, 231, 201, 232, 247, 225, 162, 25, 236, 18, 252, 78, 235, 253, 10, 7, 0, 255, 255, 184, 255, 8, 0,
  232, 255, 252, 255, 4, 0, 244, 255, 253, 255, 6, 0, 32, 0, 0, 0, 30, 0, 51, 0, 240, 255, 11, 0,
  243, 255, 240, 255, 14, 0, 229, 255, 19, 0, 44, 0, 212, 255, 1, 0, 37, 4, 82, 60, 104, 70, 73, 76,
  99, 79, 98, 75, 78, 83, 127, 59, 72, 78, 64, 98, 102, 99, 78, 63, 74, 97, 72, 46, 248, 209, 44, 60,
  4, 3, 239, 10, 8, 247, 223, 39, 10, 21, 180, 241, 18, 1, 13, 216, 18, 248, 215, 254, 251, 255, 1, 23,
  12, 224, 240, 239, 252, 6, 237, 255, 254, 37, 7, 33, 211, 233, 27, 0, 7, 19, 7, 226, 231, 27, 16, 13,
  12, 236, 225, 21, 236, 232, 245, 54, 4, 17, 10, 253, 253, 241, 250, 242, 65, 3, 218, 55, 236, 66, 230, 230,
  50, 2, 5, 39, 10, 244, 229, 28, 254, 29, 19, 246, 215, 10, 249, 226, 5, 226, 18, 14, 50, 47, 10, 211,
  11, 13, 36, 21, 231, 250, 14, 241, 244, 17, 203, 212, 251, 180, 45, 239, 254, 237, 24, 45, 255, 13, 242, 252,
  213, 230, 226, 58, 240, 232, 78, 83, 1, 17, 24, 36, 0, 212, 36, 254, 15, 27, 218, 219, 42, 250, 231, 205,
  254, 14, 225, 226, 246, 4, 40, 9, 254, 236, 173, 41, 213, 228, 40, 11, 41, 43, 244, 8, 26, 9, 27, 226,
  5, 199, 233, 101, 10, 213, 244, 45, 0, 220, 40, 204, 35, 188, 13, 24, 51, 33, 19, 225, 238, 66, 212, 195,
  91, 230, 240, 253, 250, 3, 236, 211, 245, 25, 240, 234, 26, 246, 250, 202, 10, 234, 12, 241, 234, 208, 226, 254,
  249, 227, 9, 53, 0, 233, 222, 251, 240, 13, 56, 31, 245, 251, 31, 247, 36, 0, 36, 56, 19, 8, 230, 244,
  205, 235, 8, 239, 65, 78, 242, 253, 255, 236, 48, 207, 249, 7, 254, 63, 238, 10, 242, 254, 1, 251, 1, 16,
  39, 252, 101, 6, 236, 202, 8, 34, 248, 245, 249, 234, 251, 44, 11, 1, 7, 5, 255, 10, 6, 50, 235, 35,
  26, 223, 220, 5, 11, 249, 227, 251, 1, 15, 22, 40, 241, 224, 18, 2, 46, 26, 83, 234, 6, 239, 239, 236,
  25, 20, 237, 252, 1, 203, 48, 8, 30, 6, 36, 11, 12, 20, 248, 216, 48, 255, 237, 22, 6, 9, 218, 2,
  44, 241, 14, 242, 165, 216, 217, 5, 255, 207, 255, 3, 48, 166, 6, 215, 224, 243, 248, 4, 251, 48, 220, 227,
  75, 20, 6, 29, 206, 255, 188, 100, 49, 56, 61, 19, 18, 11, 37, 4, 24, 247, 175, 3, 42, 234, 236, 196,
  40, 82, 31, 18, 22, 204, 51, 19, 236, 250, 157, 254, 80, 253, 32, 23, 23, 36, 246, 31, 192, 9, 32, 38,
  217, 27, 17, 19, 12, 19, 15, 251, 8, 7, 33, 218, 252, 238, 242, 252, 229, 228, 187, 0, 50, 1, 18, 248,
  4, 37, 0, 25, 212, 216, 247, 29, 3, 5, 32, 238, 12, 241, 36, 247, 157, 116, 246, 32, 7, 226, 21, 250,
  253, 5, 7, 3, 240, 228, 213, 253, 226, 45, 30, 8, 15, 10, 233, 247, 25, 42, 254, 6, 254, 247, 232, 13,
  8, 246, 255, 251, 63, 243, 230, 61, 127, 180, 241, 16, 237, 8, 56, 50, 22, 97, 217, 218, 202, 192, 240, 216,
  242, 245, 12, 2, 2, 245, 237, 223, 35, 242, 12, 4, 255, 241, 237, 14, 30, 77, 253, 237, 233, 244, 250, 221,
  16, 45, 17, 14, 247, 247, 241, 249, 6, 4, 243, 230, 252, 248, 3, 170, 224, 248, 23, 238, 5, 219, 45, 32,
  47, 45, 29, 28, 48, 239, 208, 56, 60, 16, 25, 23, 55, 251, 225, 21, 228, 206, 16, 48, 42, 53, 242, 226,
  57, 0, 17, 0, 169, 255, 236, 255, 176, 255, 198, 255, 20, 0, 161, 255, 198, 255, 84, 0, 17, 0, 195, 255,
  237, 255, 14, 0, 21, 0, 63, 255, 79, 255, 162, 255, 187, 255, 102, 0, 127, 255, 74, 0, 248, 255, 174, 255,
  88, 57, 45, 60, 7, 23, 196, 198, 236, 17, 1, 13, 227, 36, 255, 242, 195, 1, 227, 20, 7, 22, 225, 45,
  237, 41, 23, 255, 213, 251, 32, 232, 5, 41, 240, 38, 214, 215, 35, 3, 14, 4, 249, 19, 226, 187, 26, 253,
  5, 246, 36, 41, 225, 226, 11, 11, 214, 236, 182, 233, 10, 59, 12, 3, 247, 8, 247, 6, 182, 223, 2, 176,
  230, 89, 6, 25, 12, 199, 241, 11, 229, 31, 210, 11, 192, 224, 237, 221, 62, 0, 244, 222, 243, 221, 20, 218,
  44, 33, 244, 41, 39, 233, 207, 228, 207, 8, 0, 26, 227, 236, 234, 224, 246, 60, 29, 242, 197, 222, 42, 51,
  11, 17, 14, 248, 55, 254, 243, 242, 246, 18, 14, 246, 35, 235, 48, 78, 16, 230, 247, 214, 76, 234, 239, 247,
  251, 217, 232, 189, 19, 253, 21, 58, 66, 247, 10, 8, 239, 34, 212, 8, 222, 9, 5, 38, 225, 227, 246, 11,
  247, 0, 22, 166, 64, 255, 217, 230, 34, 36, 247, 9, 210, 201, 3, 38, 33, 247, 252, 242, 57, 231, 8, 243,
  54, 237, 14, 228, 48, 27, 42, 16, 244, 248, 240, 4, 186, 22, 0, 13, 46, 33, 20, 250, 240, 249, 47, 235,
  233, 17, 11, 220, 11, 21, 253, 41, 226, 3, 210, 4, 13, 235, 16, 87, 232, 17, 249, 238, 228, 38, 249, 242,
  16, 5, 231, 239, 225, 69, 1, 222, 181, 11, 212, 29, 241, 253, 12, 231, 237, 38, 17, 251, 77, 10, 223, 10,
  249, 33, 248, 241, 57, 219, 227, 2, 23, 2, 245, 38, 249, 180, 214, 250, 9, 236, 2, 236, 6, 29, 234, 227,
  236, 59, 224, 243, 222, 22, 25, 51, 13, 247, 44, 22, 31, 192, 30, 21, 242, 46, 242, 250, 239, 33, 41, 14,
  27, 227, 241, 245, 39, 240, 235, 255, 217, 12, 240, 251, 225, 16, 23, 247, 50, 233, 23, 63, 254, 237, 11, 150,
  4, 28, 6, 34, 10, 5, 249, 239, 247, 14, 0, 28, 238, 202, 236, 211, 18, 53, 251, 254, 246, 234, 250, 17,
  11, 7, 9, 207, 15, 10, 248, 37, 4, 253, 23, 15, 255, 219, 245, 45, 228, 33, 28, 234, 255, 25, 16, 6,
  240, 255, 23, 57, 16, 8, 238, 248, 40, 14, 225, 2, 237, 49, 246, 198, 238, 233, 5, 5, 63, 245, 211, 11,
  255, 207, 233, 195, 211, 2, 29, 8, 232, 234, 238, 18, 19, 168, 251, 9, 218, 7, 224, 4, 31, 33, 209, 213,
  229, 204, 194, 29, 2, 235, 50, 36, 41, 4, 20, 254, 10, 26, 233, 226, 198, 245, 7, 237, 238, 209, 189, 15,
  246, 235, 61, 5, 253, 27, 56, 203, 243, 221, 12, 252, 240, 44, 247, 10, 228, 4, 221, 19, 46, 38, 17, 242,
  231, 215, 201, 216, 7, 246, 11, 18, 4, 6, 56, 22, 241, 226, 237, 10, 1, 7, 16, 235, 76, 53, 212, 31,
  235, 42, 76, 233, 216, 8, 248, 252, 188, 249, 27, 1, 236, 76, 250, 248, 230, 12, 242, 28, 219, 235, 69, 67,
  8, 49, 30, 26, 16, 222, 18, 244, 242, 248, 250, 2, 227, 204, 241, 246, 28, 66, 247, 1, 223, 227, 34, 241,
  239, 220, 10, 127, 233, 8, 230, 216, 185, 2, 225, 249, 8, 248, 11, 254, 254, 39, 3, 26, 35, 26, 242, 194,
  244, 250, 12, 211, 18, 0, 27, 0, 7, 0, 5, 0, 1, 0, 71, 0, 53, 0, 27, 0, 231, 255, 90, 0,
  14, 0, 41, 0, 215, 255, 62, 0, 99, 0, 14, 0, 6, 0, 47, 0, 31, 0, 9, 0, 7, 0, 54, 0,
  218, 255, 181, 255, 101, 107, 41, 59, 102, 77, 105, 118, 90, 98, 121, 92, 93, 127, 91, 90, 51, 73, 82, 78,
  61, 65, 89, 82, 95, 93, 81, 84, 143, 21, 51, 60, 19, 18, 20, 37, 33, 202, 241, 6, 8, 20, 20, 204,
  187, 202, 31, 229, 242, 3, 30, 251, 221, 241, 12, 29, 35, 199, 238, 19, 36, 40, 230, 221, 232, 10, 28, 242,
  226, 216, 217, 215, 248, 226, 202, 204, 217, 215, 222, 23, 39, 24, 129, 153, 201, 192, 210, 246, 252, 11, 43, 32,
  10, 36, 93, 52, 13, 27, 31, 209, 240, 245, 153, 211, 197, 202, 211, 37, 7, 185, 6, 30, 16, 255, 188, 38,
  58, 220, 5, 225, 3, 33, 22, 23, 10, 233, 217, 25, 41, 60, 229, 187, 35, 20, 244, 235, 198, 31, 18, 46,
  62, 69, 205, 220, 232, 208, 231, 237, 240, 242, 202, 188, 230, 255, 39, 0, 87, 0, 39, 0, 238, 255, 6, 0,
  218, 255, 236, 255, 39, 0, 255, 255, 239, 255, 7, 0, 25, 0, 38, 0, 41, 0, 37, 0, 1, 0, 205, 255,
  230, 255, 249, 255, 13, 0, 71, 0, 246, 255, 255, 255, 47, 171, 129, 60, 108, 97, 62, 80, 108, 111, 86, 83,
  74, 96, 71, 113, 106, 127, 74, 125, 121, 85, 104, 101, 93, 65, 93, 73, 52, 5, 74, 60, 238, 5, 232, 11,
  28, 18, 0, 244, 190, 13, 4, 176, 4, 248, 232, 9, 0, 241, 238, 8, 232, 243, 10, 6, 234, 232, 21, 245,
  56, 196, 3, 219, 34, 12, 229, 255, 22, 36, 52, 215, 22, 203, 9, 250, 223, 3, 26, 244, 27, 7, 22, 179,
  2, 24, 79, 22, 218, 210, 237, 31, 4, 61, 5, 186, 24, 217, 4, 34, 246, 41, 234, 249, 246, 43, 6, 28,
  235, 234, 235, 2, 10, 76, 12, 236, 253, 226, 24, 252, 9, 194, 17, 246, 211, 243, 222, 9, 232, 251, 231, 251,
  239, 3, 245, 253, 246, 7, 32, 36, 0, 12, 12, 52, 0, 26, 245, 238, 11, 0, 16, 255, 231, 239, 206, 26,
  229, 3, 250, 242, 7, 230, 56, 246, 251, 246, 72, 45, 253, 240, 33, 37, 249, 5, 0, 2, 241, 190, 253, 225,
  18, 200, 243, 223, 24, 40, 1, 245, 255, 30, 3, 238, 74, 48, 38, 27, 192, 221, 36, 7, 61, 214, 234, 230,
  52, 23, 245, 196, 239, 34, 4, 165, 16, 15, 241, 223, 11, 19, 255, 44, 249, 5, 13, 201, 207, 202, 248, 32,
  15, 206, 229, 226, 18, 53, 250, 35, 5, 196, 2, 220, 30, 33, 30, 251, 167, 15, 16, 200, 44, 32, 231, 192,
  250, 28, 5, 27, 29, 253, 232, 244, 253, 239, 38, 222, 42, 244, 218, 23, 29, 47, 45, 16, 222, 251, 1, 223,
  30, 196, 207, 215, 251, 10, 229, 37, 224, 247, 9, 253, 224, 8, 235, 30, 236, 15, 23, 201, 237, 220, 242, 9,
  27, 239, 35, 252, 248, 58, 7, 11, 221, 196, 228, 255, 171, 245, 89, 225, 230, 8, 19, 7, 15, 251, 13, 223,
  245, 239, 196, 214, 248, 196, 233, 231, 87, 36, 7, 230, 68, 52, 8, 67, 18, 248, 236, 207, 38, 65, 251, 3,
  209, 14, 252, 52, 17, 12, 38, 208, 211, 39, 234, 244, 45, 216, 240, 237, 223, 214, 187, 249, 4, 238, 246, 254,
  3, 26, 47, 228, 254, 35, 11, 248, 226, 55, 244, 218, 4, 243, 46, 36, 59, 26, 44, 36, 15, 246, 223, 231,
  57, 49, 6, 4, 214, 255, 235, 231, 46, 33, 248, 207, 241, 240, 202, 240, 7, 246, 29, 228, 94, 252, 1, 253,
  202, 232, 15, 249, 225, 22, 22, 18, 60, 49, 240, 193, 18, 235, 16, 83, 26, 252, 6, 31, 195, 249, 188, 17,
  48, 90, 89, 43, 252, 241, 234, 45, 18, 225, 219, 251, 201, 249, 85, 199, 252, 22, 23, 202, 37, 0, 249, 207,
  246, 243, 245, 3, 27, 21, 244, 233, 254, 18, 9, 149, 25, 251, 8, 73, 226, 243, 5, 28, 227, 28, 229, 253,
  6, 23, 230, 246, 6, 204, 20, 12, 3, 38, 42, 46, 207, 12, 250, 234, 3, 248, 235, 238, 240, 200, 17, 7,
  2, 193, 230, 250, 8, 60, 31, 17, 0, 11, 23, 220, 73, 20, 233, 251, 3, 245, 220, 205, 64, 250, 245, 254,
  218, 3, 243, 253, 22, 250, 3, 199, 17, 211, 14, 238, 43, 30, 249, 60, 16, 21, 21, 40, 9, 245, 245, 18,
  37, 49, 235, 236, 45, 236, 223, 78, 80, 129, 10, 185, 143, 248, 240, 220, 6, 24, 248, 245, 1, 71, 222, 103,
  232, 231, 209, 20, 7, 11, 38, 248, 229, 40, 33, 63, 14, 212, 7, 11, 6, 212, 181, 241, 203, 255, 229, 255,
  45, 0, 134, 255, 168, 255, 228, 253, 32, 0, 225, 255, 0, 0, 188, 255, 244, 255, 2, 0, 113, 255, 50, 255,
  245, 255, 240, 255, 219, 255, 178, 255, 64, 0, 235, 254, 139, 255, 249, 255, 148, 255, 133, 255, 177, 63, 69, 60,
  254, 232, 3, 246, 33, 230, 38, 254, 222, 33, 16, 17, 247, 10, 1, 242, 41, 20, 191, 55, 249, 78, 241, 5,
  230, 245, 248, 5, 17, 18, 20, 72, 247, 231, 249, 18, 246, 9, 192, 220, 231, 27, 29, 244, 241, 201, 12, 252,
  224, 37, 179, 18, 22, 249, 210, 4, 253, 40, 226, 227, 249, 36, 10, 35, 28, 33, 2, 248, 220, 193, 27, 17,
  221, 212, 252, 11, 18, 225, 7, 17, 247, 38, 30, 53, 255, 252, 205, 210, 0, 21, 7, 220, 25, 175, 236, 245,
  248, 253, 209, 23, 28, 45, 254, 223, 20, 10, 4, 208, 20, 229, 20, 48, 249, 51, 243, 231, 4, 255, 34, 37,
  230, 80, 36, 12, 242, 239, 7, 222, 251, 241, 1, 36, 255, 249, 1, 231, 238, 232, 48, 15, 9, 35, 254, 225,
  71, 32, 70, 18, 18, 252, 39, 216, 244, 239, 227, 224, 21, 248, 44, 208, 242, 204, 4, 15, 254, 32, 231, 32,
  63, 228, 39, 239, 13, 26, 225, 244, 58, 214, 255, 31, 196, 1, 244, 211, 21, 223, 67, 220, 202, 43, 231, 11,
  222, 248, 246, 248, 255, 243, 27, 40, 195, 252, 14, 14, 239, 28, 237, 40, 188, 31, 192, 5, 70, 61, 253, 235,
  223, 217, 218, 205, 234, 236, 16, 225, 233, 43, 1, 21, 215, 224, 18, 50, 26, 253, 20, 244, 252, 211, 24, 212,
  238, 31, 232, 252, 22, 42, 50, 251, 3, 54, 4, 220, 31, 201, 233, 219, 1, 34, 218, 242, 43, 22, 32, 7,
  230, 237, 26, 14, 218, 227, 39, 231, 235, 192, 12, 205, 40, 9, 45, 253, 226, 6, 250, 84, 5, 43, 242, 251,
  254, 20, 17, 250, 9, 232, 248, 10, 241, 205, 7, 47, 25, 10, 240, 42, 76, 239, 4, 40, 17, 246, 238, 200,
  67, 36, 235, 6, 4, 203, 245, 16, 253, 49, 4, 235, 239, 24, 255, 203, 18, 48, 224, 244, 22, 221, 228, 26,
  209, 234, 27, 25, 222, 211, 42, 243, 5, 224, 238, 6, 22, 210, 252, 216, 246, 219, 38, 215, 249, 38, 4, 8,
  3, 189, 2, 54, 242, 66, 19, 244, 234, 250, 250, 225, 253, 9, 16, 234, 246, 240, 220, 56, 233, 12, 7, 20,
  20, 233, 245, 9, 238, 225, 62, 251, 36, 37, 240, 202, 10, 228, 255, 196, 248, 20, 15, 238, 184, 253, 251, 24,
  12, 236, 14, 227, 223, 187, 24, 234, 27, 201, 4, 234, 40, 251, 1, 60, 252, 190, 28, 6, 219, 230, 38, 2,
  19, 248, 13, 226, 68, 19, 55, 9, 233, 94, 36, 223, 234, 1, 245, 230, 57, 38, 235, 255, 12, 224, 228, 237,
  34, 127, 1, 242, 251, 224, 38, 23, 245, 3, 29, 20, 18, 222, 199, 204, 253, 211, 230, 5, 251, 254, 248, 17,
  17, 231, 29, 248, 207, 241, 200, 255, 9, 226, 244, 202, 6, 235, 254, 32, 242, 50, 12, 81, 239, 31, 4, 16,
  254, 22, 21, 4, 8, 15, 255, 3, 253, 48, 8, 21, 232, 17, 19, 172, 1, 20, 3, 25, 41, 35, 235, 191,
  39, 253, 16, 250, 238, 17, 255, 8, 18, 36, 252, 23, 246, 38, 212, 193, 25, 246, 205, 13, 246, 246, 198, 40,
  209, 17, 2, 3, 20, 249, 9, 92, 195, 4, 59, 8, 240, 244, 230, 15, 33, 238, 250, 225, 13, 231, 15, 2,
  19, 0, 224, 255, 19, 0, 30, 0, 33, 0, 165, 255, 41, 0, 242, 255, 240, 255, 92, 0, 207, 255, 245, 255,
  213, 255, 251, 255, 27, 0, 12, 0, 254, 255, 22, 0, 246, 255, 90, 0, 25, 0, 214, 255, 79, 255, 209, 255,
  205, 141, 172, 59, 69, 99, 90, 102, 58, 57, 88, 83, 66, 82, 112, 127, 60, 92, 77, 84, 53, 87, 91, 75,
  90, 89, 111, 60, 83, 96, 234, 59, 243, 223, 184, 192, 209, 247, 205, 146, 181, 225, 186, 145, 147, 193, 19, 245,
  23, 54, 114, 43, 8, 45, 73, 77, 38, 46, 78, 28, 29, 243, 39, 67, 73, 234, 232, 31, 34, 190, 129, 170,
  254, 235, 178, 144, 184, 50, 71, 86, 41, 35, 240, 221, 208, 230, 7, 232, 3, 81, 31, 220, 232, 218, 194, 196,
  211, 230, 223, 217, 21, 31, 177, 180, 88, 74, 11, 164, 191, 19, 205, 222, 12, 5, 199, 39, 72, 25, 11, 156,
  19, 49, 26, 13, 227, 31, 66, 220, 244, 44, 34, 25, 29, 37, 15, 9, 11, 241, 228, 224, 206, 218, 19, 44,
  63, 43, 30, 21, 75, 123, 116, 64, 210, 255, 241, 255, 202, 255, 243, 255, 25, 0, 188, 255, 29, 0, 82, 0,
  28, 0, 40, 0, 250, 255, 241, 255, 249, 255, 13, 0, 52, 0, 55, 0, 212, 255, 12, 0, 180, 255, 39, 0,
  166, 0, 44, 0, 126, 255, 209, 255, 133, 13, 133, 60, 100, 84, 78, 67, 88, 78, 76, 65, 80, 88, 74, 82,
  87, 83, 56, 64, 127, 72, 75, 81, 81, 105, 45, 105, 112, 146, 53, 60, 21, 201, 43, 26, 23, 32, 2, 242,
  31, 255, 24, 243, 233, 253, 249, 247, 45, 175, 215, 21, 253, 42, 236, 4, 27, 11, 5, 234, 226, 58, 44, 237,
  40, 23, 248, 42, 241, 221, 253, 34, 35, 10, 30, 219, 225, 15, 26, 22, 23, 75, 196, 57, 253, 219, 180, 37,
  165, 212, 39, 247, 2, 231, 41, 247, 12, 25, 3, 229, 217, 44, 244, 251, 41, 43, 26, 69, 50, 40, 217, 229,
  206, 29, 103, 167, 248, 216, 29, 243, 80, 226, 39, 69, 202, 85, 223, 200, 80, 30, 224, 249, 26, 235, 192, 60,
  197, 86, 78, 226, 31, 254, 57, 18, 223, 57, 95, 239, 249, 15, 34, 27, 25, 19, 15, 218, 197, 7, 247, 0,
  251, 23, 103, 30, 35, 184, 2, 255, 224, 1, 34, 224, 242, 14, 16, 24, 243, 239, 240, 245, 211, 3, 52, 252,
  11, 237, 192, 231, 205, 40, 255, 61, 178, 203, 245, 173, 9, 215, 226, 241, 203, 222, 253, 216, 239, 235, 10, 223,
  186, 246, 240, 32, 190, 246, 6, 35, 245, 40, 27, 225, 26, 53, 218, 93, 29, 248, 253, 252, 36, 251, 4, 6,
  255, 27, 38, 244, 206, 237, 222, 247, 182, 2, 31, 1, 230, 188, 50, 11, 10, 221, 25, 70, 250, 25, 5, 245,
  251, 26, 15, 179, 4, 35, 44, 239, 48, 212, 213, 3, 217, 41, 253, 251, 217, 197, 206, 4, 235, 31, 38, 240,
  228, 226, 221, 211, 215, 3, 233, 231, 10, 236, 193, 29, 42, 232, 249, 202, 248, 12, 19, 229, 195, 185, 33, 225,
  235, 239, 203, 26, 195, 254, 238, 31, 17, 5, 31, 7, 226, 1, 223, 252, 228, 232, 209, 62, 213, 219, 247, 4,
  241, 205, 8, 222, 213, 76, 224, 228, 207, 12, 249, 221, 242, 232, 197, 238, 77, 246, 36, 224, 224, 219, 20, 219,
  216, 244, 1, 29, 33, 240, 251, 23, 27, 5, 24, 254, 244, 210, 253, 29, 4, 236, 5, 247, 245, 72, 36, 209,
  32, 245, 1, 60, 234, 219, 231, 248, 253, 3, 11, 239, 255, 232, 10, 1, 36, 191, 24, 247, 251, 234, 34, 245,
  48, 243, 10, 242, 157, 36, 254, 18, 45, 178, 189, 242, 64, 0, 231, 6, 229, 5, 19, 231, 232, 18, 236, 240,
  255, 11, 17, 39, 27, 213, 4, 31, 2, 59, 0, 240, 54, 217, 1, 6, 249, 17, 249, 11, 243, 228, 233, 1,
  242, 11, 245, 3, 14, 241, 93, 247, 73, 12, 238, 69, 253, 15, 240, 254, 247, 251, 14, 1, 41, 209, 249, 6,
  249, 7, 6, 248, 212, 12, 236, 217, 187, 245, 228, 32, 245, 194, 250, 0, 111, 50, 9, 12, 214, 242, 10, 19,
  13, 241, 215, 253, 234, 2, 5, 244, 34, 0, 254, 10, 16, 207, 10, 129, 233, 41, 219, 50, 24, 217, 203, 30,
  227, 197, 252, 244, 42, 209, 250, 226, 13, 223, 236, 41, 237, 56, 222, 253, 49, 43, 12, 250, 241, 239, 18, 1,
  24, 243, 239, 4, 224, 227, 235, 20, 22, 233, 247, 10, 34, 236, 8, 181, 247, 51, 1, 236, 197, 245, 13, 8,
  238, 12, 34, 27, 33, 211, 14, 255, 235, 45, 31, 213, 237, 199, 238, 3, 244, 36, 246, 1, 37, 231, 54, 12,
  38, 36, 49, 249, 15, 214, 205, 8, 227, 218, 241, 5, 45, 201, 5, 56, 20, 0, 252, 255, 103, 255, 187, 255,
  181, 255, 1, 255, 119, 255, 69, 255, 171, 255, 231, 255, 84, 255, 193, 255, 179, 255, 198, 255, 240, 254, 78, 255,
  119, 255, 232, 255, 89, 0, 79, 254, 1, 0, 100, 255, 63, 255, 135, 255, 242, 209, 53, 60, 27, 247, 247, 10,
  9, 235, 53, 9, 220, 204, 35, 190, 222, 26, 2, 240, 223, 7, 3, 20, 232, 241, 60, 218, 189, 21, 248, 239,
  233, 59, 10, 250, 230, 52, 239, 24, 7, 235, 21, 11, 49, 255, 17, 50, 31, 17, 207, 32, 61, 225, 244, 14,
  224, 0, 20, 240, 195, 216, 247, 254, 251, 98, 12, 207, 237, 20, 7, 210, 254, 47, 8, 18, 2, 225, 214, 243,
  239, 39, 227, 4, 243, 235, 255, 47, 7, 202, 95, 244, 241, 68, 43, 226, 252, 5, 70, 16, 212, 78, 45, 29,
  227, 243, 225, 248, 254, 225, 236, 197, 248, 240, 194, 68, 8, 2, 69, 245, 242, 245, 40, 2, 25, 233, 31, 4,
  215, 241, 205, 247, 72, 24, 0, 87, 1, 226, 32, 254, 225, 217, 49, 26, 241, 192, 51, 255, 244, 160, 236, 230,
  30, 14, 221, 25, 252, 14, 246, 22, 32, 243, 31, 7, 222, 31, 44, 253, 1, 210, 234, 240, 235, 30, 247, 30,
  242, 62, 1, 250, 242, 3, 39, 181, 23, 28, 27, 232, 238, 219, 242, 228, 11, 55, 198, 66, 250, 225, 245, 41,
  5, 82, 77, 251, 251, 9, 17, 39, 225, 232, 72, 253, 245, 88, 35, 182, 0, 44, 202, 13, 194, 206, 48, 11,
  14, 224, 254, 14, 3, 20, 0, 236, 4, 127, 218, 41, 6, 209, 40, 4, 252, 234, 9, 212, 241, 185, 253, 241,
  246, 25, 235, 253, 230, 39, 254, 225, 23, 34, 249, 29, 17, 165, 189, 72, 32, 228, 247, 21, 23, 224, 36, 224,
  230, 0, 212, 220, 217, 216, 42, 60, 246, 74, 47, 230, 23, 26, 251, 64, 230, 6, 8, 3, 221, 238, 5, 255,
  250, 0, 36, 189, 237, 248, 5, 66, 254, 184, 215, 13, 49, 242, 4, 184, 36, 244, 208, 252, 243, 238, 229, 232,
  213, 41, 20, 249, 222, 34, 226, 11, 21, 223, 36, 32, 212, 29, 183, 253, 202, 50, 219, 37, 33, 1, 72, 225,
  231, 236, 218, 4, 80, 50, 249, 231, 1, 64, 158, 250, 64, 229, 25, 36, 211, 28, 190, 33, 2, 237, 246, 8,
  74, 238, 226, 5, 243, 244, 32, 40, 13, 221, 40, 12, 16, 229, 108, 30, 22, 39, 17, 254, 2, 65, 231, 45,
  4, 183, 212, 230, 50, 240, 220, 58, 0, 231, 207, 19, 35, 203, 150, 217, 242, 9, 20, 3, 211, 9, 32, 239,
  39, 224, 251, 5, 48, 16, 243, 7, 200, 178, 82, 234, 6, 185, 21, 18, 245, 214, 57, 10, 251, 47, 214, 4,
  6, 248, 254, 221, 222, 27, 178, 41, 16, 20, 131, 227, 208, 21, 217, 48, 37, 6, 21, 227, 185, 13, 233, 244,
  15, 246, 244, 16, 8, 46, 9, 181, 6, 56, 9, 23, 249, 235, 198, 167, 4, 62, 17, 254, 67, 250, 252, 20,
  224, 10, 234, 243, 7, 215, 210, 239, 44, 49, 31, 248, 4, 241, 249, 246, 13, 16, 20, 34, 250, 223, 48, 21,
  15, 3, 210, 227, 104, 231, 197, 5, 7, 250, 186, 20, 2, 231, 62, 200, 45, 37, 248, 248, 0, 205, 40, 233,
  173, 9, 253, 232, 231, 51, 66, 41, 5, 19, 33, 202, 231, 28, 235, 247, 3, 2, 221, 252, 250, 3, 229, 6,
  9, 62, 35, 255, 230, 0, 25, 220, 255, 22, 43, 241, 38, 54, 207, 116, 3, 150, 224, 5, 139, 0, 230, 254,
  66, 0, 170, 0, 113, 255, 84, 0, 237, 255, 30, 0, 28, 0, 42, 0, 235, 255, 57, 0, 17, 0, 45, 0,
  197, 255, 218, 255, 228, 255, 68, 0, 113, 0, 214, 0, 55, 255, 140, 255, 63, 0, 7, 0, 104, 26, 28, 60,
  77, 110, 83, 46, 78, 177, 32, 51, 53, 65, 51, 213, 52, 52, 69, 42, 49, 62, 50, 127, 64, 56, 195, 89,
  198, 137, 245, 59, 20, 43, 247, 204, 3, 11, 236, 218, 40, 46, 8, 43, 4, 45, 27, 37, 21, 129, 18, 185,
  56, 17, 202, 249, 74, 0, 55, 35, 14, 60, 60, 13, 10, 240, 210, 213, 221, 229, 11, 246, 250, 255, 28, 207,
  254, 7, 23, 215, 243, 14, 16, 239, 43, 194, 247, 180, 252, 215, 16, 248, 28, 129, 230, 254, 237, 2, 219, 15,
  239, 242, 241, 50, 63, 52, 207, 216, 185, 12, 219, 201, 3, 24, 0, 21, 189, 216, 25, 23, 251, 42, 229, 230,
  186, 233, 35, 227, 25, 219, 86, 206, 9, 28, 135, 255, 120, 0, 250, 255, 109, 0, 192, 255, 234, 255, 24, 0,
  129, 0, 192, 255, 161, 255, 91, 0, 192, 255, 223, 255, 47, 0, 227, 255, 149, 255, 98, 0, 61, 0, 114, 0,
  199, 255, 25, 0, 229, 255, 176, 255, 66, 0, 73, 45, 72, 60, 2, 254, 253, 0, 252, 6, 253, 252, 0, 0,
  255, 255, 254, 5, 255, 244, 13, 255, 3, 2, 255, 249, 1, 2, 2, 254, 251, 253, 255, 6, 250, 247, 7, 4,
  246, 254, 252, 7, 18, 243, 16, 16, 0, 254, 4, 2, 1, 0, 19, 10, 5, 57, 8, 6, 243, 244, 16, 6,
  235, 23, 11, 9, 182, 41, 175, 229, 42, 13, 1, 35, 251, 34, 220, 12, 254, 176, 238, 221, 245, 43, 215, 236,
  21, 0, 238, 210, 59, 231, 127, 22, 21, 14, 251, 238, 21, 216, 13, 245, 14, 26, 240, 32, 19, 30, 244, 239,
  13, 244, 4, 9, 245, 246, 4, 246, 231, 237, 6, 243, 226, 233, 29, 9, 17, 42, 236, 255, 235, 5, 24, 39,
  11, 37, 11, 30, 174, 26, 163, 7, 16, 251, 15, 26, 15, 22, 194, 8, 235, 216, 20, 245, 255, 229, 228, 244,
  244, 226, 217, 191, 62, 246, 115, 6, 20, 21, 242, 235, 9, 234, 16, 243, 13, 14, 245, 33, 18, 12, 5, 249,
  10, 246, 247, 16, 242, 240, 254, 255, 215, 229, 12, 242, 235, 238, 0, 251, 254, 2, 253, 248, 253, 4, 255, 254,
  1, 2, 253, 14, 13, 252, 254, 250, 0, 255, 255, 248, 248, 254, 0, 254, 253, 255, 0, 250, 253, 2, 255, 254,
  255, 3, 254, 9, 12, 249, 255, 247, 1, 255, 255, 248, 251, 253, 0, 255, 252, 252, 0, 253, 252, 0, 254, 255,
  255, 4, 255, 6, 11, 250, 1, 245, 1, 254, 0, 249, 255, 252, 253, 1, 251, 251, 0, 2, 253, 255, 254, 1,
  255, 3, 0, 5, 8, 253, 2, 246, 255, 253, 0, 252, 1, 254, 252, 3, 252, 249, 0, 5, 254, 255, 1, 0,
  1, 0, 2, 6, 7, 1, 2, 250, 0, 254, 255, 0, 0, 255, 0, 7, 255, 251, 0, 4, 255, 0, 0, 255,
  255, 254, 4, 4, 8, 3, 2, 253, 2, 255, 255, 255, 255, 255, 2, 7, 2, 252, 254, 3, 253, 2, 2, 252,
  252, 253, 2, 1, 9, 5, 1, 0, 5, 0, 0, 255, 254, 255, 1, 5, 4, 254, 253, 5, 252, 2, 2, 249,
  253, 252, 255, 255, 6, 4, 254, 4, 7, 255, 1, 3, 255, 254, 3, 4, 3, 1, 253, 5, 253, 0, 255, 250,
  255, 251, 254, 0, 3, 6, 255, 5, 6, 0, 2, 5, 0, 251, 6, 3, 2, 4, 255, 7, 0, 255, 254, 254,
  254, 252, 255, 2, 254, 8, 5, 4, 3, 1, 3, 6, 254, 249, 4, 1, 2, 4, 1, 6, 2, 0, 1, 255,
  254, 254, 0, 2, 251, 6, 6, 3, 1, 2, 1, 6, 254, 248, 1, 255, 2, 4, 2, 1, 2, 1, 4, 254,
  255, 253, 5, 1, 250, 3, 4, 4, 1, 3, 1, 4, 254, 250, 0, 250, 255, 4, 5, 254, 0, 1, 5, 253,
  0, 252, 14, 0, 250, 5, 4, 6, 3, 1, 0, 0, 0, 0, 250, 250, 254, 4, 5, 252, 1, 0, 4, 254,
  2, 254, 12, 1, 247, 3, 2, 9, 255, 251, 255, 0, 2, 6, 250, 1, 254, 2, 1, 252, 9, 0, 1, 2,
  3, 2, 0, 252, 239, 246, 7, 4, 248, 247, 252, 1, 5, 3, 252, 2, 3, 255, 251, 251, 12, 254, 3, 6,
  3, 4, 248, 244, 240, 240, 6, 0, 245, 249, 251, 4, 6, 2, 3, 255, 3, 254, 252, 251, 10, 255, 4, 8,
  4, 254, 253, 244, 249, 244, 254, 254, 248, 2, 4, 0, 8, 4, 3, 250, 3, 1, 1, 254, 1, 0, 0, 7,
  2, 1, 255, 249, 0, 1, 248, 2, 250, 7, 5, 1, 6, 12, 3, 254, 2, 3, 5, 2, 0, 0, 250, 7,
  254, 5, 246, 251, 250, 1, 246, 4, 253, 7, 0, 0, 2, 6, 4, 253, 251, 3, 255, 2, 253, 254, 252, 6,
  254, 1, 248, 254, 251, 7, 241, 6, 255, 6, 1, 252, 253, 1, 9, 0, 225, 255, 207, 0, 175, 254, 76, 0,
  242, 0, 248, 254, 106, 0, 149, 0, 127, 0, 104, 0, 91, 0, 68, 0, 44, 0, 40, 0, 37, 0, 12, 0,
  244, 255, 230, 255, 224, 255, 222, 255, 241, 255, 3, 0, 247, 255, 186, 255, 166, 255, 162, 255, 132, 255, 133, 6,
  58, 59, 105, 84, 103, 122
};

const unsigned sotto_tts_sweet_len = 17326;
const unsigned char sotto_tts_sweet[] = {
  83, 84, 84, 83, 1, 0, 32, 0, 64, 0, 12, 0, 32, 0, 3, 0, 3, 0, 5, 0, 1, 0, 28, 0,
  50, 0, 0, 0, 134, 67, 0, 0, 98, 196, 9, 60, 246, 245, 43, 187, 73, 76, 9, 255, 4, 217, 48, 37,
  234, 32, 55, 57, 58, 63, 213, 55, 232, 129, 62, 0, 250, 15, 241, 5, 1, 251, 212, 247, 8, 17, 31, 24,
  203, 27, 0, 39, 24, 66, 183, 41, 13, 213, 238, 241, 230, 10, 232, 40, 0, 40, 215, 11, 8, 222, 7, 17,
  205, 240, 243, 31, 17, 40, 199, 22, 63, 190, 238, 245, 216, 246, 242, 26, 19, 45, 194, 28, 49, 200, 242, 250,
  218, 19, 238, 49, 27, 74, 224, 50, 25, 187, 237, 0, 220, 8, 230, 53, 8, 56, 215, 25, 23, 208, 1, 7,
  227, 250, 232, 246, 28, 0, 4, 248, 15, 1, 252, 249, 39, 244, 34, 6, 253, 248, 10, 211, 246, 1, 237, 28,
  8, 254, 3, 8, 0, 248, 251, 228, 240, 32, 249, 26, 213, 5, 248, 14, 8, 237, 12, 240, 251, 0, 252, 250,
  20, 27, 28, 25, 10, 239, 4, 44, 56, 8, 0, 8, 9, 17, 5, 6, 8, 229, 252, 41, 12, 236, 14, 20,
  251, 2, 22, 1, 249, 253, 10, 34, 45, 50, 12, 240, 242, 0, 7, 236, 244, 230, 0, 29, 9, 17, 29, 252,
  0, 12, 51, 25, 236, 242, 26, 16, 57, 10, 18, 14, 3, 9, 31, 250, 235, 220, 13, 19, 18, 231, 36, 14,
  17, 8, 25, 249, 255, 254, 25, 53, 37, 42, 12, 238, 245, 17, 13, 250, 236, 239, 253, 20, 252, 13, 10, 245,
  43, 8, 12, 15, 216, 26, 5, 56, 249, 12, 252, 27, 38, 19, 255, 245, 225, 253, 244, 36, 244, 235, 10, 20,
  238, 2, 25, 19, 240, 5, 18, 61, 2, 8, 235, 21, 208, 1, 27, 6, 245, 211, 238, 26, 237, 252, 243, 43,
  243, 231, 31, 250, 202, 23, 7, 59, 252, 7, 237, 33, 248, 236, 14, 222, 205, 255, 250, 42, 249, 224, 4, 23,
  236, 4, 52, 235, 176, 30, 25, 28, 250, 47, 28, 253, 236, 9, 42, 219, 187, 254, 12, 14, 239, 9, 40, 253,
  29, 5, 2, 16, 222, 0, 234, 0, 32, 34, 10, 27, 15, 11, 213, 219, 38, 227, 0, 24, 22, 223, 227, 27,
  239, 251, 220, 201, 24, 231, 3, 13, 17, 254, 232, 12, 215, 229, 228, 230, 35, 214, 15, 241, 34, 220, 245, 14,
  20, 6, 249, 255, 50, 229, 223, 22, 239, 241, 218, 232, 246, 39, 232, 5, 255, 3, 46, 7, 218, 254, 6, 253,
  26, 13, 208, 40, 40, 248, 1, 28, 240, 244, 2, 14, 222, 0, 2, 230, 7, 211, 30, 248, 225, 30, 41, 8,
  10, 250, 10, 246, 6, 240, 10, 229, 9, 50, 255, 234, 232, 18, 254, 27, 232, 244, 7, 23, 18, 216, 252, 245,
  250, 16, 245, 230, 0, 2, 235, 15, 12, 246, 26, 37, 232, 36, 28, 27, 1, 9, 6, 228, 251, 15, 241, 36,
  250, 213, 249, 232, 16, 237, 34, 235, 252, 246, 22, 228, 245, 233, 245, 243, 0, 255, 12, 234, 2, 248, 13, 225,
  239, 196, 237, 253, 10, 16, 15, 227, 249, 12, 251, 227, 239, 246, 247, 245, 245, 20, 251, 230, 238, 8, 249, 230,
  214, 237, 241, 247, 223, 38, 248, 224, 233, 239, 241, 240, 235, 250, 13, 2, 247, 37, 235, 224, 221, 31, 214, 232,
  26, 28, 13, 2, 228, 17, 220, 217, 6, 227, 192, 226, 247, 230, 16, 218, 9, 6, 217, 226, 13, 223, 19, 245,
  45, 28, 1, 17, 244, 15, 247, 243, 5, 236, 207, 221, 23, 204, 238, 39, 13, 12, 24, 252, 246, 241, 241, 242,
  241, 8, 234, 21, 23, 242, 15, 249, 252, 239, 241, 243, 25, 198, 194, 41, 35, 254, 34, 252, 245, 241, 12, 21,
  251, 23, 250, 254, 3, 11, 251, 230, 246, 6, 228, 227, 16, 2, 244, 249, 4, 2, 6, 237, 1, 4, 248, 231,
  8, 18, 235, 245, 1, 17, 47, 2, 214, 243, 3, 231, 16, 41, 228, 235, 238, 15, 26, 226, 215, 209, 1, 235,
  252, 11, 247, 248, 3, 9, 11, 234, 248, 9, 241, 234, 30, 242, 239, 241, 5, 5, 253, 233, 9, 248, 16, 222,
  14, 6, 233, 1, 224, 234, 41, 27, 205, 242, 247, 235, 18, 254, 230, 0, 15, 244, 20, 209, 250, 230, 9, 1,
  5, 7, 17, 239, 255, 3, 222, 23, 24, 19, 25, 235, 15, 235, 227, 196, 41, 27, 17, 251, 234, 32, 0, 49,
  30, 243, 21, 254, 224, 21, 235, 20, 252, 10, 51, 2, 76, 150, 144, 59, 31, 231, 248, 15, 7, 198, 83, 36,
  236, 12, 203, 184, 239, 19, 214, 197, 53, 135, 0, 224, 5, 207, 236, 212, 69, 14, 40, 8, 216, 222, 103, 21,
  235, 193, 236, 227, 202, 250, 255, 246, 211, 239, 198, 127, 64, 228, 72, 34, 241, 64, 255, 249, 249, 46, 191, 59,
  7, 234, 212, 42, 45, 233, 26, 237, 240, 192, 248, 254, 22, 14, 25, 71, 222, 237, 182, 13, 80, 14, 45, 36,
  31, 47, 236, 165, 4, 24, 14, 42, 249, 16, 246, 34, 229, 239, 234, 3, 40, 52, 209, 236, 164, 204, 241, 233,
  194, 49, 249, 192, 253, 251, 12, 189, 204, 0, 116, 83, 11, 21, 240, 143, 63, 47, 245, 226, 215, 176, 23, 61,
  251, 49, 31, 58, 229, 17, 165, 66, 150, 203, 5, 48, 227, 249, 229, 8, 252, 0, 223, 29, 207, 251, 249, 37,
  254, 4, 206, 202, 208, 10, 232, 202, 210, 14, 0, 254, 230, 253, 203, 250, 234, 209, 238, 233, 52, 30, 206, 188,
  75, 7, 28, 30, 35, 4, 253, 86, 152, 197, 43, 244, 26, 0, 187, 194, 36, 48, 50, 3, 243, 35, 235, 213,
  53, 38, 180, 255, 4, 5, 45, 101, 159, 186, 1, 242, 29, 24, 191, 8, 248, 17, 233, 41, 66, 10, 45, 185,
  174, 242, 19, 200, 238, 243, 222, 22, 211, 2, 37, 249, 4, 222, 241, 58, 15, 64, 203, 233, 213, 142, 226, 213,
  76, 99, 245, 16, 47, 199, 234, 244, 226, 172, 246, 238, 226, 41, 176, 22, 37, 219, 202, 15, 240, 87, 229, 129,
  231, 248, 11, 8, 35, 247, 230, 244, 252, 225, 227, 9, 231, 8, 174, 239, 235, 54, 181, 246, 37, 25, 28, 241,
  27, 1, 205, 50, 50, 6, 71, 184, 254, 35, 1, 86, 53, 17, 253, 60, 236, 196, 12, 208, 12, 91, 252, 25,
  35, 246, 4, 230, 231, 3, 225, 99, 253, 250, 227, 49, 43, 4, 241, 224, 40, 245, 19, 54, 227, 212, 30, 3,
  0, 26, 231, 210, 222, 38, 212, 15, 244, 0, 199, 32, 247, 30, 36, 1, 252, 46, 235, 41, 53, 65, 196, 53,
  8, 157, 30, 246, 20, 238, 10, 234, 196, 255, 252, 61, 185, 2, 198, 210, 30, 0, 206, 255, 10, 0, 225, 255,
  29, 0, 0, 0, 208, 255, 3, 0, 238, 255, 19, 0, 226, 255, 209, 255, 6, 0, 250, 255, 212, 255, 18, 0,
  192, 255, 251, 255, 241, 255, 242, 255, 238, 255, 183, 255, 26, 0, 5, 0, 51, 0, 17, 0, 8, 0, 183, 255,
  15, 0, 243, 255, 246, 255, 243, 255, 155, 233, 60, 60, 233, 202, 173, 76, 32, 4, 248, 41, 217, 1, 0, 2,
  29, 70, 28, 253, 253, 194, 87, 20, 246, 250, 60, 228, 250, 9, 35, 43, 238, 215, 2, 8, 193, 16, 246, 57,
  13, 6, 249, 252, 250, 244, 52, 66, 5, 248, 255, 241, 226, 19, 16, 55, 44, 15, 25, 252, 0, 41, 58, 249,
  221, 48, 2, 59, 61, 238, 193, 203, 44, 196, 249, 216, 191, 19, 32, 23, 44, 212, 17, 30, 252, 224, 189, 3,
  225, 3, 242, 101, 127, 20, 253, 217, 228, 7, 239, 5, 244, 10, 19, 94, 255, 237, 164, 253, 250, 226, 231, 51,
  237, 19, 0, 255, 35, 47, 6, 12, 30, 12, 104, 10, 0, 3, 19, 18, 197, 246, 236, 72, 154, 252, 245, 229,
  46, 217, 12, 9, 232, 216, 6, 55, 250, 248, 21, 143, 3, 226, 233, 28, 205, 226, 247, 2, 253, 49, 27, 252,
  249, 60, 218, 244, 5, 0, 254, 255, 2, 0, 248, 255, 16, 0, 231, 255, 226, 255, 4, 0, 21, 0, 11, 0,
  26, 0, 40, 0, 245, 255, 239, 255, 236, 255, 19, 0, 1, 0, 1, 0, 243, 255, 5, 0, 240, 255, 252, 255,
  224, 255, 252, 255, 6, 0, 249, 255, 5, 0, 5, 0, 19, 0, 250, 255, 2, 0, 4, 0, 21, 209, 49, 60,
  74, 119, 111, 98, 124, 103, 123, 75, 67, 88, 81, 119, 83, 80, 81, 92, 80, 72, 101, 79, 71, 83, 120, 113,
  104, 77, 108, 78, 127, 80, 100, 121, 213, 104, 52, 60, 3, 16, 23, 255, 224, 228, 28, 232, 251, 14, 244, 22,
  225, 248, 241, 254, 240, 244, 1, 238, 254, 22, 33, 247, 242, 242, 12, 23, 29, 29, 243, 196, 254, 223, 224, 27,
  31, 247, 225, 17, 35, 5, 254, 246, 6, 13, 17, 246, 0, 252, 222, 13, 236, 230, 36, 13, 243, 17, 14, 3,
  246, 34, 8, 235, 228, 13, 221, 46, 207, 33, 16, 22, 234, 215, 234, 40, 4, 244, 0, 7, 0, 3, 1, 19,
  238, 8, 221, 234, 5, 17, 242, 19, 225, 5, 29, 30, 16, 31, 10, 6, 1, 7, 7, 16, 32, 202, 14, 34,
  34, 41, 14, 247, 231, 33, 10, 20, 13, 243, 11, 217, 127, 29, 254, 35, 68, 252, 12, 230, 228, 214, 32, 24,
  23, 11, 251, 0, 250, 253, 33, 44, 248, 240, 9, 6, 7, 232, 236, 9, 226, 245, 32, 239, 243, 241, 242, 20,
  230, 244, 234, 21, 17, 242, 244, 245, 248, 232, 24, 33, 2, 2, 236, 4, 243, 251, 31, 240, 253, 254, 245, 14,
  15, 241, 228, 244, 223, 5, 242, 252, 15, 246, 9, 251, 234, 209, 6, 239, 254, 18, 3, 242, 1, 21, 19, 38,
  1, 254, 39, 10, 255, 226, 10, 20, 246, 5, 27, 215, 246, 235, 251, 255, 203, 228, 31, 210, 7, 242, 15, 29,
  247, 42, 19, 9, 8, 23, 238, 242, 19, 19, 28, 15, 9, 7, 27, 233, 252, 8, 203, 213, 249, 29, 242, 238,
  237, 243, 247, 233, 9, 242, 26, 223, 252, 36, 14, 230, 5, 233, 5, 72, 246, 23, 9, 2, 233, 217, 250, 253,
  235, 255, 17, 2, 25, 14, 31, 25, 252, 243, 233, 203, 14, 21, 18, 237, 32, 11, 47, 8, 249, 250, 236, 236,
  250, 33, 31, 225, 246, 241, 7, 4, 251, 20, 210, 17, 253, 6, 17, 237, 255, 7, 21, 27, 234, 249, 16, 235,
  239, 11, 219, 6, 8, 241, 245, 234, 237, 15, 18, 220, 16, 14, 17, 26, 32, 252, 30, 240, 49, 236, 216, 1,
  205, 242, 30, 232, 4, 29, 228, 15, 232, 21, 19, 205, 248, 3, 240, 243, 213, 2, 15, 243, 9, 18, 41, 6,
  247, 20, 243, 59, 0, 248, 62, 23, 250, 16, 1, 242, 234, 235, 246, 10, 215, 14, 220, 254, 203, 243, 12, 211,
  235, 248, 225, 213, 157, 27, 206, 17, 5, 244, 11, 220, 28, 47, 24, 19, 31, 18, 224, 215, 40, 5, 18, 224,
  204, 225, 5, 235, 237, 34, 248, 18, 233, 244, 248, 241, 246, 246, 249, 246, 235, 53, 20, 10, 251, 13, 232, 11,
  238, 253, 243, 11, 245, 243, 216, 36, 247, 14, 232, 255, 252, 19, 0, 26, 241, 23, 249, 18, 11, 34, 10, 34,
  26, 28, 244, 233, 244, 244, 238, 17, 227, 242, 243, 18, 11, 251, 229, 33, 14, 17, 245, 26, 33, 247, 19, 62,
  243, 225, 12, 9, 253, 230, 20, 37, 239, 251, 17, 11, 243, 227, 244, 249, 35, 11, 4, 195, 242, 1, 22, 252,
  15, 27, 226, 250, 25, 250, 253, 20, 254, 248, 17, 243, 233, 30, 247, 16, 3, 41, 241, 11, 239, 0, 221, 1,
  29, 254, 176, 32, 221, 245, 10, 3, 14, 3, 2, 233, 201, 5, 21, 4, 6, 11, 240, 7, 13, 237, 7, 229,
  27, 246, 242, 33, 237, 244, 251, 254, 253, 72, 217, 14, 248, 11, 221, 11, 13, 49, 21, 10, 246, 15, 16, 245,
  246, 25, 6, 248, 250, 1, 244, 20, 12, 0, 241, 246, 254, 12, 226, 248, 27, 246, 4, 223, 6, 215, 250, 231,
  223, 242, 209, 232, 229, 43, 15, 24, 101, 65, 234, 208, 2, 216, 13, 12, 0, 48, 228, 239, 8, 244, 247, 8,
  226, 214, 191, 41, 37, 67, 224, 14, 1, 25, 21, 18, 250, 9, 244, 3, 228, 0, 8, 3, 255, 6, 237, 247,
  240, 24, 236, 12, 7, 243, 233, 227, 222, 249, 7, 228, 4, 226, 45, 14, 248, 58, 213, 243, 16, 251, 74, 21,
  13, 0, 7, 19, 241, 29, 242, 35, 252, 230, 247, 238, 234, 32, 216, 3, 11, 240, 188, 37, 18, 11, 211, 20,
  252, 12, 69, 6, 17, 239, 239, 10, 251, 49, 41, 223, 252, 253, 255, 10, 18, 253, 223, 35, 242, 29, 20, 249,
  230, 16, 11, 238, 0, 8, 1, 232, 187, 248, 25, 224, 1, 34, 244, 12, 247, 17, 237, 2, 254, 19, 14, 226,
  2, 7, 243, 22, 9, 10, 249, 210, 212, 249, 15, 13, 242, 207, 49, 31, 238, 232, 206, 230, 52, 254, 252, 38,
  4, 245, 10, 252, 243, 5, 246, 250, 9, 2, 211, 1, 253, 254, 248, 234, 7, 204, 3, 28, 3, 26, 233, 225,
  236, 253, 202, 10, 7, 251, 6, 30, 253, 8, 224, 248, 6, 252, 28, 28, 231, 15, 251, 228, 30, 20, 40, 25,
  208, 13, 19, 0, 255, 13, 6, 250, 0, 32, 180, 12, 35, 247, 14, 252, 246, 14, 248, 244, 214, 33, 228, 22,
  39, 14, 25, 13, 255, 25, 231, 228, 18, 222, 231, 254, 235, 227, 5, 216, 226, 31, 213, 202, 218, 188, 50, 10,
  187, 236, 219, 220, 190, 57, 175, 68, 210, 60, 245, 39, 49, 52, 34, 242, 12, 25, 198, 205, 34, 14, 202, 201,
  185, 15, 24, 204, 231, 255, 41, 231, 30, 11, 199, 19, 217, 41, 241, 38, 5, 0, 248, 14, 216, 15, 251, 64,
  49, 27, 247, 11, 246, 237, 3, 15, 225, 38, 31, 239, 223, 222, 251, 215, 250, 6, 241, 217, 15, 245, 242, 15,
  217, 0, 252, 7, 35, 229, 236, 22, 252, 16, 248, 25, 32, 237, 207, 39, 252, 244, 252, 12, 216, 249, 2, 20,
  6, 22, 233, 221, 238, 11, 230, 23, 211, 251, 9, 224, 9, 239, 250, 251, 231, 6, 238, 242, 235, 6, 240, 239,
  252, 0, 9, 14, 3, 228, 236, 209, 249, 242, 15, 223, 226, 252, 5, 4, 250, 9, 21, 225, 5, 231, 241, 19,
  27, 228, 243, 15, 215, 255, 224, 255, 220, 255, 195, 255, 223, 255, 240, 255, 227, 255, 194, 255, 171, 255, 189, 255,
  254, 255, 202, 255, 71, 255, 181, 255, 199, 255, 193, 255, 60, 0, 164, 255, 254, 255, 41, 0, 118, 255, 147, 255,
  167, 255, 199, 255, 214, 255, 210, 255, 156, 255, 189, 255, 42, 255, 7, 0, 7, 0, 249, 255, 242, 103, 12, 60,
  216, 71, 34, 255, 234, 26, 23, 242, 26, 0, 213, 247, 96, 27, 210, 20, 249, 49, 19, 10, 20, 2, 239, 250,
  228, 11, 20, 7, 34, 26, 15, 53, 18, 252, 247, 233, 34, 228, 233, 46, 251, 211, 32, 8, 54, 7, 216, 248,
  24, 9, 255, 249, 190, 19, 42, 254, 245, 11, 47, 229, 225, 251, 57, 246, 64, 29, 224, 0, 0, 234, 253, 225,
  25, 22, 249, 3, 103, 10, 3, 20, 240, 10, 16, 247, 223, 255, 227, 21, 240, 214, 9, 222, 38, 232, 40, 0,
  3, 240, 252, 195, 35, 250, 244, 52, 237, 11, 36, 237, 79, 15, 20, 42, 247, 219, 247, 11, 231, 251, 238, 189,
  2, 244, 224, 220, 8, 248, 45, 238, 13, 227, 233, 29, 223, 0, 2, 14, 16, 213, 41, 247, 254, 243, 41, 12,
  241, 0, 172, 14, 17, 250, 19, 10, 20, 203, 203, 222, 238, 20, 228, 12, 17, 21, 192, 31, 7, 198, 249, 5,
  221, 21, 8, 9, 241, 225, 227, 51, 215, 9, 196, 242, 252, 26, 249, 199, 7, 16, 22, 233, 32, 13, 244, 39,
  219, 8, 4, 1, 212, 34, 33, 252, 24, 48, 239, 37, 25, 253, 253, 247, 9, 3, 239, 251, 224, 33, 239, 20,
  249, 193, 71, 216, 209, 35, 45, 202, 43, 252, 52, 233, 229, 11, 69, 252, 218, 221, 2, 30, 28, 26, 247, 21,
  6, 218, 214, 254, 237, 19, 253, 235, 253, 7, 4, 11, 242, 19, 25, 243, 40, 240, 224, 254, 11, 233, 2, 4,
  241, 244, 250, 6, 238, 11, 13, 248, 238, 248, 8, 4, 188, 0, 248, 236, 1, 5, 129, 0, 31, 27, 221, 239,
  42, 9, 2, 229, 12, 10, 39, 220, 252, 1, 232, 216, 72, 11, 2, 236, 29, 252, 62, 250, 243, 240, 231, 226,
  221, 250, 233, 9, 71, 252, 42, 24, 255, 18, 166, 246, 2, 232, 16, 43, 232, 19, 246, 254, 0, 224, 241, 5,
  243, 4, 231, 13, 18, 252, 224, 210, 200, 7, 23, 253, 46, 31, 48, 11, 184, 253, 243, 250, 210, 39, 17, 17,
  12, 190, 201, 240, 12, 9, 210, 28, 28, 1, 212, 220, 254, 15, 243, 14, 230, 38, 10, 209, 21, 222, 19, 10,
  232, 9, 16, 254, 236, 2, 61, 18, 1, 220, 242, 37, 157, 30, 1, 240, 255, 253, 6, 242, 41, 218, 250, 214,
  242, 209, 244, 5, 30, 20, 188, 6, 31, 14, 227, 29, 212, 14, 6, 6, 8, 214, 40, 5, 2, 236, 21, 24,
  7, 9, 18, 35, 32, 225, 49, 248, 227, 13, 243, 10, 207, 16, 8, 239, 221, 33, 255, 15, 37, 42, 27, 1,
  189, 12, 207, 12, 219, 238, 244, 254, 253, 253, 11, 249, 0, 251, 235, 7, 49, 25, 206, 45, 16, 45, 240, 18,
  18, 59, 245, 16, 8, 229, 19, 219, 28, 0, 213, 19, 143, 38, 25, 1, 192, 228, 240, 13, 41, 249, 249, 241,
  21, 245, 235, 55, 24, 16, 221, 7, 20, 225, 223, 34, 224, 24, 17, 19, 17, 233, 39, 227, 215, 248, 18, 235,
  235, 29, 232, 14, 51, 0, 37, 54, 10, 213, 236, 44, 2, 205, 42, 231, 29, 10, 241, 13, 20, 13, 24, 196,
  73, 204, 9, 247, 7, 223, 251, 247, 6, 231, 230, 15, 57, 54, 231, 229, 229, 30, 248, 22, 30, 241, 7, 247,
  10, 19, 1, 19, 11, 233, 248, 1, 40, 72, 7, 209, 1, 254, 229, 222, 10, 228, 7, 249, 216, 24, 225, 44,
  231, 47, 74, 219, 10, 18, 250, 1, 11, 23, 32, 232, 1, 2, 254, 250, 36, 248, 22, 254, 23, 247, 12, 228,
  25, 10, 56, 18, 48, 245, 3, 241, 11, 229, 20, 9, 249, 29, 211, 188, 10, 250, 215, 240, 29, 32, 213, 246,
  59, 22, 49, 12, 234, 213, 43, 219, 186, 10, 4, 20, 35, 29, 246, 249, 35, 215, 254, 248, 239, 250, 245, 241,
  220, 237, 255, 237, 9, 237, 175, 213, 5, 24, 0, 54, 57, 227, 236, 5, 254, 49, 33, 242, 212, 252, 247, 236,
  15, 248, 226, 233, 221, 237, 255, 40, 247, 236, 242, 18, 185, 18, 245, 14, 250, 251, 9, 222, 234, 42, 57, 253,
  231, 233, 252, 247, 12, 221, 231, 5, 67, 215, 14, 231, 10, 43, 225, 25, 23, 223, 2, 242, 13, 29, 28, 212,
  1, 219, 2, 35, 236, 217, 250, 2, 214, 234, 220, 246, 237, 10, 242, 38, 248, 247, 249, 1, 20, 209, 250, 37,
  4, 1, 35, 22, 239, 36, 251, 242, 9, 245, 224, 11, 28, 33, 184, 8, 8, 18, 243, 247, 206, 13, 195, 28,
  10, 1, 69, 237, 18, 45, 242, 29, 16, 206, 245, 228, 251, 10, 49, 41, 248, 217, 55, 204, 234, 251, 235, 39,
  31, 8, 5, 255, 20, 220, 49, 18, 236, 222, 244, 251, 0, 246, 214, 220, 204, 11, 215, 236, 247, 11, 224, 252,
  252, 11, 63, 218, 21, 20, 73, 23, 9, 4, 61, 250, 3, 253, 210, 249, 3, 247, 244, 20, 226, 13, 25, 12,
  174, 232, 242, 47, 38, 225, 236, 221, 29, 242, 251, 7, 237, 249, 253, 0, 17, 199, 196, 2, 14, 9, 3, 236,
  245, 250, 13, 245, 234, 0, 217, 31, 247, 206, 234, 245, 26, 227, 222, 240, 250, 9, 229, 252, 63, 202, 40, 241,
  191, 60, 243, 185, 253, 32, 253, 236, 242, 43, 12, 234, 15, 247, 227, 238, 229, 236, 247, 8, 245, 235, 30, 253,
  5, 25, 229, 52, 205, 195, 209, 220, 22, 247, 30, 245, 35, 28, 4, 240, 239, 249, 14, 252, 17, 239, 31, 9,
  244, 254, 240, 3, 4, 29, 2, 3, 27, 216, 40, 43, 227, 50, 3, 19, 243, 219, 253, 0, 216, 12, 20, 208,
  248, 252, 252, 241, 49, 0, 254, 215, 86, 4, 13, 251, 241, 31, 242, 242, 31, 231, 23, 218, 108, 31, 194, 17,
  255, 22, 227, 252, 224, 26, 19, 25, 209, 85, 244, 6, 1, 9, 43, 234, 4, 0, 12, 0, 38, 0, 235, 255,
  9, 0, 6, 0, 211, 255, 252, 255, 228, 255, 196, 255, 12, 0, 7, 0, 234, 255, 43, 0, 232, 255, 189, 255,
  8, 0, 226, 255, 7, 0, 57, 0, 35, 0, 239, 255, 247, 255, 29, 0, 253, 255, 251, 255, 228, 255, 218, 255,
  254, 255, 48, 0, 12, 0, 238, 255, 130, 212, 222, 58, 103, 80, 93, 105, 83, 68, 112, 67, 102, 90, 112, 86,
  61, 34, 67, 112, 91, 127, 66, 65, 100, 72, 77, 48, 79, 58, 74, 104, 98, 47, 61, 95, 238, 110, 72, 60,
  254, 254, 179, 240, 5, 255, 244, 252, 49, 243, 240, 224, 245, 35, 252, 248, 249, 255, 62, 249, 248, 243, 228, 83,
  10, 15, 205, 220, 45, 253, 15, 19, 236, 247, 254, 6, 31, 54, 6, 184, 0, 27, 55, 67, 11, 6, 4, 186,
  195, 7, 254, 0, 57, 234, 250, 255, 25, 235, 239, 215, 254, 10, 37, 81, 39, 4, 11, 0, 90, 13, 253, 250,
  242, 199, 238, 0, 252, 65, 36, 255, 249, 247, 19, 36, 20, 6, 11, 34, 218, 246, 11, 36, 237, 82, 255, 247,
  238, 222, 129, 236, 4, 20, 48, 70, 25, 13, 48, 216, 207, 28, 1, 251, 227, 99, 0, 0, 242, 238, 97, 10,
  7, 24, 19, 8, 28, 254, 239, 61, 17, 5, 7, 11, 42, 184, 240, 251, 248, 43, 233, 249, 179, 5, 14, 5,
  13, 243, 247, 80, 204, 238, 2, 11, 49, 72, 0, 248, 224, 198, 53, 255, 19, 0, 19, 0, 252, 255, 10, 0,
  251, 255, 13, 0, 5, 0, 5, 0, 30, 0, 255, 255, 15, 0, 222, 255, 242, 255, 253, 255, 217, 255, 232, 255,
  18, 0, 1, 0, 22, 0, 254, 255, 22, 0, 5, 0, 1, 0, 11, 0, 206, 255, 6, 0, 1, 0, 6, 0,
  250, 255, 8, 0, 22, 0, 234, 255, 70, 132, 59, 60, 89, 101, 79, 85, 87, 64, 81, 102, 66, 76, 86, 65,
  114, 127, 97, 98, 94, 85, 74, 73, 78, 65, 107, 100, 87, 93, 73, 106, 97, 85, 106, 73, 72, 76, 25, 60,
  31, 43, 211, 234, 39, 209, 44, 0, 14, 25, 225, 23, 17, 209, 246, 65, 45, 20, 251, 247, 229, 18, 237, 21,
  4, 10, 11, 254, 5, 13, 19, 21, 25, 38, 255, 14, 3, 254, 5, 196, 11, 248, 231, 44, 33, 248, 233, 190,
  243, 21, 1, 233, 11, 238, 228, 253, 18, 253, 249, 246, 251, 37, 56, 230, 241, 234, 13, 32, 204, 235, 28, 158,
  36, 23, 230, 14, 44, 15, 227, 232, 43, 66, 9, 249, 5, 233, 239, 15, 253, 0, 46, 221, 250, 38, 44, 22,
  17, 0, 21, 218, 240, 244, 249, 18, 248, 254, 9, 17, 236, 27, 236, 246, 20, 227, 22, 244, 222, 244, 29, 33,
  237, 255, 234, 251, 1, 6, 4, 10, 53, 14, 203, 238, 240, 16, 21, 197, 244, 250, 251, 18, 39, 2, 221, 42,
  9, 47, 207, 220, 22, 235, 240, 2, 7, 248, 225, 235, 250, 0, 24, 242, 216, 20, 237, 4, 14, 225, 1, 224,
  12, 17, 245, 12, 41, 215, 4, 0, 27, 18, 249, 203, 201, 5, 230, 217, 6, 17, 215, 255, 248, 15, 197, 240,
  233, 1, 233, 15, 244, 26, 43, 213, 19, 36, 32, 25, 253, 230, 235, 3, 6, 16, 223, 42, 236, 13, 3, 242,
  19, 238, 247, 15, 4, 246, 253, 250, 250, 55, 16, 29, 255, 238, 18, 225, 28, 253, 24, 217, 217, 210, 220, 56,
  221, 51, 237, 230, 220, 224, 221, 241, 232, 243, 221, 250, 5, 29, 27, 28, 49, 43, 29, 14, 204, 223, 246, 1,
  253, 237, 7, 246, 249, 13, 230, 52, 62, 250, 38, 12, 194, 43, 17, 213, 241, 207, 41, 235, 12, 241, 42, 55,
  64, 230, 17, 242, 235, 232, 39, 244, 40, 215, 51, 228, 46, 34, 199, 243, 76, 48, 50, 249, 27, 27, 50, 221,
  251, 220, 250, 250, 0, 15, 13, 232, 1, 42, 3, 23, 168, 253, 247, 230, 31, 243, 36, 225, 16, 30, 7, 13,
  244, 243, 242, 8, 11, 241, 4, 183, 11, 18, 245, 241, 252, 13, 198, 45, 0, 234, 235, 13, 7, 46, 235, 8,
  227, 203, 213, 245, 17, 37, 15, 5, 9, 24, 250, 238, 253, 43, 35, 30, 230, 252, 53, 249, 7, 222, 231, 5,
  251, 17, 0, 9, 206, 3, 19, 5, 250, 248, 225, 237, 253, 15, 3, 228, 227, 1, 4, 34, 26, 225, 28, 233,
  12, 195, 10, 238, 12, 255, 240, 238, 12, 15, 4, 17, 23, 248, 11, 26, 4, 7, 248, 238, 41, 248, 13, 63,
  11, 221, 8, 38, 224, 246, 252, 247, 38, 227, 49, 44, 245, 20, 246, 182, 235, 237, 26, 219, 252, 231, 227, 8,
  234, 52, 246, 242, 19, 19, 8, 224, 223, 1, 215, 28, 18, 236, 246, 26, 228, 228, 241, 84, 5, 201, 0, 246,
  37, 34, 40, 243, 7, 12, 231, 245, 228, 34, 6, 25, 185, 231, 200, 254, 236, 208, 255, 229, 15, 3, 233, 241,
  7, 254, 252, 62, 3, 236, 239, 251, 8, 33, 247, 242, 3, 222, 9, 1, 5, 45, 251, 19, 7, 183, 61, 13,
  4, 240, 69, 21, 246, 15, 12, 15, 193, 158, 247, 247, 5, 17, 252, 217, 247, 199, 228, 240, 18, 233, 24, 207,
  242, 209, 21, 232, 242, 242, 230, 251, 8, 43, 39, 0, 206, 242, 240, 221, 5, 249, 227, 41, 250, 16, 4, 212,
  53, 235, 250, 238, 226, 241, 10, 246, 34, 28, 248, 17, 16, 207, 52, 10, 19, 242, 1, 14, 14, 251, 3, 172,
  251, 20, 24, 7, 4, 5, 247, 7, 229, 55, 17, 240, 245, 25, 14, 10, 221, 46, 71, 229, 212, 178, 253, 35,
  41, 247, 11, 224, 5, 251, 255, 241, 32, 216, 7, 245, 8, 249, 15, 18, 20, 22, 4, 234, 55, 217, 244, 18,
  20, 254, 14, 255, 0, 241, 28, 21, 23, 237, 11, 233, 35, 3, 232, 10, 22, 15, 26, 48, 10, 245, 12, 243,
  15, 249, 247, 234, 28, 19, 5, 221, 216, 237, 225, 28, 18, 39, 232, 244, 255, 252, 17, 46, 232, 4, 21, 213,
  229, 6, 219, 2, 16, 20, 49, 11, 18, 227, 8, 5, 28, 225, 23, 25, 53, 12, 214, 246, 4, 241, 3, 249,
  5, 9, 254, 236, 247, 1, 26, 246, 12, 26, 20, 24, 254, 230, 247, 236, 60, 200, 241, 43, 6, 248, 255, 6,
  34, 31, 31, 4, 81, 1, 255, 243, 54, 208, 233, 1, 226, 251, 6, 207, 13, 229, 248, 239, 3, 225, 203, 253,
  222, 216, 241, 62, 17, 241, 208, 218, 10, 28, 255, 202, 48, 27, 209, 8, 247, 0, 234, 222, 241, 10, 239, 251,
  241, 28, 10, 1, 224, 241, 13, 4, 30, 27, 246, 13, 52, 247, 25, 30, 244, 249, 54, 19, 251, 234, 10, 81,
  242, 16, 248, 19, 247, 15, 236, 228, 22, 242, 212, 236, 3, 158, 192, 6, 233, 5, 249, 252, 218, 14, 38, 19,
  22, 24, 20, 234, 236, 38, 23, 25, 23, 250, 0, 249, 5, 235, 50, 254, 217, 248, 0, 56, 3, 244, 249, 9,
  25, 12, 254, 243, 17, 250, 35, 246, 3, 15, 30, 26, 213, 24, 33, 10, 35, 35, 3, 2, 7, 18, 159, 242,
  26, 4, 0, 1, 253, 12, 21, 249, 212, 222, 229, 26, 255, 13, 3, 244, 8, 234, 3, 5, 1, 1, 8, 0,
  32, 17, 228, 27, 11, 249, 214, 0, 15, 3, 209, 242, 3, 14, 5, 245, 49, 241, 240, 37, 237, 5, 0, 14,
  246, 239, 224, 206, 246, 224, 3, 242, 58, 254, 19, 233, 24, 25, 250, 235, 238, 242, 12, 225, 6, 0, 21, 240,
  250, 2, 208, 200, 249, 211, 46, 250, 247, 240, 237, 238, 230, 248, 14, 254, 239, 26, 205, 247, 12, 230, 244, 234,
  228, 15, 6, 231, 127, 39, 14, 17, 255, 10, 239, 3, 247, 220, 212, 193, 45, 225, 17, 43, 68, 243, 26, 231,
  219, 5, 229, 232, 13, 202, 3, 250, 223, 201, 5, 1, 233, 8, 24, 3, 204, 255, 122, 255, 224, 255, 1, 0,
  48, 0, 145, 255, 246, 255, 201, 255, 132, 255, 174, 255, 210, 255, 140, 255, 203, 255, 231, 255, 176, 255, 191, 255,
  208, 255, 13, 0, 178, 255, 170, 255, 42, 0, 8, 0, 181, 255, 186, 255, 222, 255, 237, 255, 239, 255, 31, 0,
  220, 255, 224, 255, 222, 255, 247, 255, 48, 80, 3, 60, 37, 43, 5, 5, 0, 48, 194, 11, 8, 242, 29, 204,
  50, 16, 4, 16, 221, 246, 18, 38, 177, 27, 25, 254, 245, 248, 219, 51, 218, 42, 2, 243, 47, 218, 61, 224,
  219, 7, 41, 241, 8, 1, 24, 25, 198, 236, 255, 18, 5, 225, 199, 52, 15, 7, 39, 222, 4, 228, 245, 31,
  19, 55, 246, 233, 253, 240, 210, 45, 12, 192, 238, 30, 211, 250, 2, 253, 15, 15, 37, 252, 35, 18, 246, 19,
  11, 231, 251, 182, 246, 238, 222, 21, 226, 234, 254, 38, 229, 249, 8, 203, 247, 70, 6, 253, 25, 0, 9, 251,
  30, 205, 213, 36, 43, 251, 236, 241, 220, 7, 230, 217, 254, 57, 44, 12, 57, 11, 5, 237, 27, 1, 245, 251,
  217, 7, 17, 23, 76, 12, 209, 211, 11, 242, 7, 170, 221, 39, 224, 11, 48, 17, 249, 24, 2, 21, 32, 35,
  18, 244, 7, 22, 248, 234, 9, 9, 247, 63, 204, 20, 75, 45, 4, 26, 48, 221, 7, 1, 2, 252, 8, 238,
  11, 232, 14, 208, 195, 35, 232, 252, 14, 50, 12, 249, 46, 5, 6, 27, 247, 19, 63, 27, 214, 17, 226, 222,
  204, 10, 56, 250, 40, 179, 228, 62, 242, 0, 23, 232, 254, 49, 220, 16, 244, 247, 1, 28, 205, 7, 28, 236,
  8, 44, 26, 246, 51, 8, 11, 247, 249, 219, 37, 231, 56, 197, 250, 27, 251, 228, 220, 239, 224, 251, 230, 22,
  226, 18, 237, 19, 3, 252, 7, 11, 189, 34, 201, 235, 3, 27, 21, 0, 49, 252, 33, 12, 252, 233, 232, 253,
  30, 207, 16, 1, 207, 8, 248, 21, 255, 17, 8, 222, 184, 20, 243, 24, 15, 238, 52, 234, 246, 252, 12, 206,
  246, 17, 8, 45, 41, 231, 31, 8, 232, 240, 28, 233, 255, 207, 157, 4, 244, 29, 9, 230, 33, 225, 39, 250,
  232, 38, 141, 226, 19, 8, 241, 5, 38, 249, 4, 11, 2, 43, 235, 208, 17, 3, 30, 243, 187, 12, 30, 44,
  223, 207, 252, 242, 217, 245, 3, 21, 28, 253, 214, 18, 247, 204, 195, 208, 44, 62, 180, 237, 13, 23, 236, 214,
  36, 255, 242, 2, 236, 19, 27, 229, 236, 190, 255, 243, 64, 17, 2, 224, 136, 244, 1, 221, 190, 245, 227, 184,
  251, 198, 245, 3, 12, 210, 250, 6, 240, 11, 240, 29, 8, 53, 12, 10, 255, 29, 245, 19, 198, 221, 245, 217,
  32, 229, 26, 23, 1, 7, 243, 228, 227, 248, 57, 182, 5, 215, 241, 247, 67, 254, 248, 39, 28, 14, 230, 235,
  52, 251, 246, 240, 16, 245, 11, 6, 28, 19, 38, 197, 17, 222, 230, 34, 241, 184, 16, 254, 211, 200, 21, 188,
  237, 9, 38, 242, 23, 243, 28, 210, 24, 241, 248, 248, 48, 88, 17, 218, 236, 76, 228, 243, 73, 224, 252, 232,
  36, 229, 5, 241, 217, 221, 54, 15, 248, 233, 235, 19, 249, 226, 5, 195, 0, 9, 253, 1, 90, 18, 211, 12,
  201, 243, 19, 255, 42, 12, 193, 229, 3, 249, 59, 209, 202, 38, 255, 58, 28, 223, 225, 238, 2, 230, 32, 253,
  11, 36, 251, 9, 255, 16, 40, 44, 10, 41, 218, 225, 76, 0, 222, 216, 213, 224, 4, 248, 226, 238, 43, 44,
  28, 241, 219, 224, 233, 25, 220, 196, 239, 236, 17, 252, 228, 9, 249, 47, 5, 27, 239, 35, 246, 16, 15, 9,
  38, 235, 227, 224, 44, 217, 53, 1, 243, 236, 243, 172, 243, 41, 249, 221, 10, 222, 11, 26, 215, 25, 217, 240,
  63, 215, 21, 28, 193, 218, 253, 207, 250, 26, 246, 243, 228, 16, 39, 247, 3, 19, 46, 238, 59, 220, 6, 31,
  238, 238, 20, 254, 26, 23, 22, 226, 224, 25, 226, 17, 202, 236, 200, 235, 223, 249, 48, 228, 191, 249, 9, 37,
  30, 249, 49, 5, 9, 216, 215, 239, 247, 238, 3, 235, 46, 241, 56, 251, 27, 3, 216, 228, 45, 25, 7, 9,
  10, 253, 16, 44, 5, 255, 207, 198, 187, 248, 219, 81, 230, 28, 21, 31, 202, 20, 18, 30, 32, 247, 207, 5,
  206, 233, 174, 254, 218, 13, 244, 226, 215, 234, 248, 23, 23, 250, 250, 234, 244, 240, 80, 230, 224, 235, 36, 41,
  26, 214, 7, 9, 3, 251, 241, 5, 29, 14, 6, 251, 69, 255, 26, 22, 212, 224, 245, 25, 17, 18, 246, 231,
  2, 197, 236, 252, 25, 235, 5, 12, 238, 3, 137, 0, 33, 30, 211, 44, 13, 9, 240, 241, 244, 252, 226, 1,
  17, 18, 206, 250, 172, 51, 84, 12, 10, 217, 244, 246, 252, 16, 229, 241, 215, 209, 18, 6, 254, 11, 206, 22,
  26, 252, 252, 36, 239, 189, 219, 238, 44, 24, 9, 26, 6, 60, 3, 234, 67, 13, 8, 0, 244, 186, 8, 32,
  50, 19, 247, 4, 8, 232, 214, 1, 230, 226, 54, 4, 222, 250, 241, 206, 224, 198, 235, 252, 35, 253, 252, 5,
  246, 19, 31, 251, 6, 5, 250, 22, 127, 4, 26, 248, 241, 251, 51, 22, 25, 13, 24, 207, 67, 252, 228, 10,
  241, 238, 199, 225, 16, 12, 200, 17, 66, 252, 198, 44, 11, 24, 248, 242, 191, 15, 232, 12, 13, 255, 191, 226,
  37, 74, 204, 247, 235, 8, 232, 255, 252, 242, 239, 41, 2, 7, 208, 237, 10, 253, 223, 212, 243, 21, 28, 232,
  23, 79, 219, 10, 56, 244, 235, 63, 10, 251, 249, 216, 4, 183, 253, 246, 244, 20, 254, 12, 12, 255, 20, 23,
  226, 3, 6, 58, 244, 30, 59, 9, 235, 200, 243, 255, 5, 2, 12, 234, 220, 12, 254, 9, 11, 11, 210, 22,
  239, 186, 23, 242, 26, 213, 217, 75, 24, 231, 216, 241, 17, 7, 234, 2, 248, 12, 255, 227, 201, 38, 232, 17,
  4, 8, 187, 247, 70, 59, 38, 209, 55, 34, 39, 5, 38, 245, 254, 6, 243, 227, 223, 242, 0, 71, 210, 246,
  1, 234, 0, 222, 229, 255, 181, 255, 15, 0, 203, 255, 22, 0, 228, 255, 234, 255, 2, 0, 215, 255, 4, 0,
  245, 255, 205, 255, 239, 255, 70, 0, 238, 255, 32, 0, 254, 255, 14, 0, 19, 0, 244, 255, 30, 0, 239, 255,
  64, 0, 227, 255, 60, 0, 254, 255, 218, 255, 246, 255, 223, 255, 237, 255, 222, 255, 10, 0, 191, 113, 255, 58,
  93, 113, 87, 93, 69, 87, 96, 50, 82, 75, 79, 86, 66, 91, 65, 84, 67, 89, 42, 74, 62, 56, 89, 127,
  60, 73, 72, 63, 58, 27, 85, 68, 222, 255, 48, 60, 0, 1, 183, 241, 2, 253, 241, 243, 51, 235, 6, 11,
  216, 62, 252, 10, 11, 17, 30, 0, 248, 220, 68, 242, 5, 14, 12, 67, 241, 255, 7, 200, 16, 3, 253, 248,
  247, 5, 138, 234, 247, 224, 4, 38, 61, 4, 62, 56, 205, 253, 252, 14, 223, 58, 15, 7, 210, 85, 246, 238,
  243, 193, 67, 76, 16, 0, 194, 7, 253, 242, 12, 40, 49, 52, 2, 10, 22, 68, 2, 253, 255, 36, 225, 38,
  28, 249, 9, 129, 16, 241, 4, 31, 238, 72, 215, 252, 8, 88, 195, 217, 4, 2, 243, 81, 30, 14, 227, 10,
  235, 60, 247, 236, 57, 59, 32, 190, 216, 25, 237, 0, 6, 25, 206, 191, 0, 5, 23, 176, 235, 224, 247, 37,
  38, 43, 1, 233, 203, 48, 215, 231, 200, 208, 207, 43, 40, 253, 221, 210, 152, 231, 246, 249, 8, 46, 13, 239,
  35, 69, 10, 37, 4, 0, 7, 0, 248, 255, 11, 0, 249, 255, 12, 0, 242, 255, 250, 255, 255, 255, 18, 0,
  10, 0, 233, 255, 252, 255, 2, 0, 253, 255, 10, 0, 33, 0, 18, 0, 16, 0, 15, 0, 19, 0, 33, 0,
  21, 0, 246, 255, 18, 0, 13, 0, 248, 255, 255, 255, 249, 255, 229, 255, 3, 0, 226, 255, 112, 35, 71, 60,
  88, 86, 95, 104, 106, 102, 81, 104, 77, 71, 75, 65, 89, 92, 89, 97, 92, 62, 79, 102, 90, 88, 78, 95,
  92, 85, 96, 55, 72, 127, 94, 80, 149, 161, 34, 60, 25, 1, 20, 18, 228, 3, 19, 5, 10, 250, 25, 11,
  254, 4, 211, 46, 246, 243, 255, 230, 235, 250, 211, 4, 238, 203, 38, 253, 242, 228, 20, 4, 237, 30, 52, 19,
  249, 13, 250, 14, 21, 15, 233, 23, 6, 209, 24, 246, 10, 4, 42, 239, 226, 232, 13, 243, 253, 247, 3, 11,
  223, 240, 32, 10, 208, 229, 222, 255, 20, 4, 254, 235, 242, 224, 70, 30, 234, 14, 227, 194, 226, 247, 251, 249,
  1, 58, 211, 245, 75, 241, 230, 235, 18, 35, 44, 30, 235, 222, 233, 218, 15, 207, 201, 254, 232, 221, 19, 242,
  26, 11, 27, 200, 10, 235, 239, 235, 8, 35, 238, 254, 17, 7, 243, 8, 22, 48, 227, 9, 231, 24, 242, 239,
  35, 32, 8, 192, 12, 254, 253, 9, 236, 231, 32, 243, 240, 10, 17, 215, 238, 210, 222, 237, 6, 22, 6, 251,
  211, 6, 29, 241, 239, 244, 226, 250, 47, 220, 255, 240, 87, 16, 227, 9, 19, 16, 233, 200, 32, 237, 0, 252,
  247, 27, 220, 248, 39, 247, 229, 8, 23, 38, 14, 43, 19, 15, 250, 1, 7, 39, 252, 43, 10, 5, 14, 11,
  239, 228, 255, 247, 7, 241, 246, 230, 253, 244, 2, 46, 254, 235, 235, 243, 218, 10, 24, 13, 12, 230, 236, 222,
  17, 253, 207, 4, 246, 27, 255, 233, 54, 58, 5, 5, 28, 251, 232, 236, 247, 24, 0, 243, 40, 240, 10, 232,
  4, 251, 230, 3, 35, 239, 230, 226, 254, 5, 6, 50, 228, 215, 61, 13, 49, 5, 21, 223, 1, 223, 6, 237,
  23, 245, 214, 255, 246, 24, 62, 222, 231, 14, 215, 17, 54, 220, 204, 250, 249, 23, 221, 222, 255, 0, 64, 246,
  245, 5, 229, 6, 229, 250, 0, 229, 11, 55, 235, 11, 9, 16, 239, 240, 24, 52, 222, 24, 249, 255, 25, 246,
  242, 252, 231, 223, 249, 237, 50, 25, 21, 28, 11, 11, 225, 4, 8, 34, 62, 244, 30, 5, 248, 33, 234, 3,
  24, 16, 220, 20, 50, 212, 55, 47, 238, 1, 35, 247, 249, 11, 226, 0, 6, 52, 28, 244, 53, 228, 250, 40,
  8, 253, 211, 252, 243, 1, 50, 251, 242, 237, 238, 11, 217, 253, 63, 17, 229, 236, 195, 25, 10, 47, 254, 241,
  32, 246, 19, 49, 249, 9, 231, 187, 7, 30, 219, 12, 82, 230, 43, 2, 11, 205, 22, 238, 31, 210, 229, 222,
  237, 47, 6, 253, 230, 15, 218, 251, 4, 254, 253, 3, 224, 230, 240, 230, 7, 28, 2, 249, 3, 250, 25, 232,
  242, 17, 216, 22, 222, 253, 29, 228, 230, 17, 209, 23, 20, 9, 221, 29, 232, 250, 16, 23, 14, 235, 249, 33,
  6, 5, 243, 12, 255, 252, 24, 18, 241, 22, 18, 228, 209, 18, 30, 20, 240, 34, 19, 12, 242, 10, 39, 241,
  21, 247, 0, 248, 33, 242, 13, 3, 27, 4, 252, 245, 232, 252, 197, 251, 249, 4, 21, 249, 229, 5, 34, 46,
  61, 239, 49, 45, 40, 215, 19, 5, 172, 208, 247, 39, 24, 7, 251, 22, 28, 243, 6, 7, 21, 34, 245, 221,
  6, 229, 40, 243, 215, 213, 230, 15, 0, 44, 13, 226, 35, 68, 197, 10, 11, 202, 58, 31, 236, 1, 65, 13,
  88, 16, 226, 10, 233, 22, 229, 251, 14, 187, 225, 35, 238, 202, 255, 9, 30, 13, 242, 2, 218, 227, 23, 16,
  34, 28, 210, 37, 27, 246, 185, 200, 228, 17, 239, 16, 36, 232, 9, 241, 10, 204, 251, 23, 228, 227, 8, 30,
  31, 208, 13, 15, 54, 10, 229, 242, 228, 240, 250, 34, 11, 0, 255, 254, 18, 241, 16, 245, 11, 39, 9, 5,
  12, 218, 46, 26, 1, 250, 35, 22, 229, 201, 231, 242, 238, 250, 16, 9, 7, 8, 235, 249, 242, 233, 255, 227,
  27, 25, 239, 4, 245, 7, 28, 38, 254, 246, 236, 25, 32, 27, 236, 205, 254, 247, 15, 231, 247, 238, 26, 30,
  17, 245, 237, 212, 222, 1, 227, 22, 249, 35, 232, 127, 6, 4, 247, 253, 81, 26, 3, 206, 18, 229, 27, 252,
  210, 239, 5, 67, 245, 231, 24, 16, 59, 239, 49, 240, 211, 221, 250, 244, 29, 229, 238, 2, 37, 202, 253, 32,
  227, 10, 24, 41, 239, 47, 7, 7, 207, 16, 225, 220, 16, 34, 253, 45, 75, 43, 53, 21, 22, 3, 35, 181,
  249, 232, 249, 245, 14, 11, 226, 205, 40, 37, 221, 26, 242, 47, 247, 83, 239, 169, 6, 9, 30, 224, 221, 195,
  51, 216, 10, 239, 242, 234, 27, 238, 88, 244, 196, 1, 195, 75, 53, 9, 49, 213, 58, 51, 2, 232, 61, 4,
  21, 13, 253, 194, 235, 28, 10, 252, 1, 36, 2, 47, 39, 233, 250, 22, 7, 241, 21, 245, 239, 20, 33, 251,
  253, 242, 254, 4, 11, 226, 227, 53, 205, 4, 13, 235, 28, 247, 6, 22, 13, 213, 239, 204, 51, 208, 233, 215,
  232, 7, 237, 3, 199, 4, 238, 216, 2, 3, 19, 39, 25, 7, 20, 37, 8, 8, 25, 3, 246, 244, 253, 15,
  223, 9, 40, 39, 226, 0, 215, 253, 252, 6, 19, 11, 220, 13, 12, 5, 22, 10, 246, 231, 232, 198, 12, 36,
  35, 239, 5, 246, 247, 238, 242, 235, 233, 17, 7, 216, 2, 244, 222, 250, 193, 7, 195, 251, 61, 47, 36, 199,
  17, 240, 73, 34, 233, 234, 56, 5, 62, 2, 16, 12, 4, 5, 16, 31, 246, 212, 239, 4, 28, 221, 253, 29,
  230, 63, 247, 253, 46, 17, 229, 7, 239, 56, 22, 4, 179, 218, 46, 34, 68, 209, 25, 187, 3, 12, 95, 76,
  194, 237, 224, 226, 31, 203, 238, 230, 16, 240, 230, 0, 37, 38, 29, 245, 232, 221, 0, 19, 21, 72, 15, 237,
  241, 26, 39, 216, 214, 253, 228, 23, 251, 5, 19, 251, 237, 249, 2, 213, 226, 3, 202, 213, 255, 246, 223, 2,
  242, 221, 197, 251, 229, 255, 10, 0, 2, 0, 16, 0, 228, 255, 198, 255, 89, 0, 82, 0, 208, 255, 48, 0,
  178, 255, 148, 255, 135, 255, 223, 255, 251, 255, 27, 0, 213, 255, 160, 255, 229, 255, 43, 0, 43, 0, 39, 0,
  216, 255, 219, 255, 254, 254, 199, 255, 175, 255, 12, 0, 190, 255, 6, 0, 169, 255, 201, 255, 172, 58, 41, 60,
  226, 10, 254, 20, 217, 246, 9, 212, 30, 31, 236, 22, 35, 11, 239, 30, 216, 248, 220, 11, 250, 10, 213, 38,
  254, 252, 10, 60, 42, 1, 28, 2, 37, 16, 253, 61, 241, 246, 216, 0, 249, 253, 33, 243, 48, 14, 1, 239,
  28, 241, 246, 8, 193, 10, 208, 21, 31, 255, 46, 37, 24, 11, 254, 222, 243, 34, 230, 20, 23, 8, 19, 235,
  31, 218, 19, 27, 238, 17, 248, 8, 1, 13, 10, 2, 44, 242, 232, 207, 15, 23, 39, 253, 168, 9, 241, 246,
  0, 244, 30, 15, 252, 249, 6, 215, 216, 29, 8, 215, 16, 226, 212, 198, 246, 245, 5, 5, 250, 255, 34, 21,
  13, 1, 20, 32, 10, 3, 50, 234, 217, 248, 27, 248, 232, 24, 248, 195, 216, 5, 247, 215, 20, 5, 241, 254,
  21, 7, 20, 220, 13, 1, 245, 231, 253, 35, 222, 209, 2, 218, 226, 10, 12, 227, 11, 246, 1, 17, 243, 232,
  17, 251, 48, 19, 9, 195, 253, 231, 9, 14, 237, 8, 34, 41, 249, 37, 25, 240, 24, 19, 245, 254, 9, 223,
  242, 38, 10, 35, 236, 8, 242, 12, 28, 243, 28, 64, 29, 19, 21, 246, 21, 252, 234, 219, 21, 2, 10, 35,
  2, 19, 225, 226, 3, 218, 213, 14, 9, 241, 234, 14, 23, 51, 242, 241, 41, 241, 6, 41, 250, 241, 2, 233,
  240, 7, 14, 202, 8, 229, 19, 216, 10, 1, 255, 235, 19, 9, 1, 33, 227, 238, 251, 52, 254, 53, 254, 212,
  232, 246, 33, 27, 31, 227, 254, 21, 59, 253, 4, 232, 240, 250, 30, 12, 9, 239, 26, 10, 246, 1, 255, 17,
  227, 1, 229, 26, 3, 8, 41, 206, 43, 247, 220, 28, 252, 27, 20, 24, 241, 228, 20, 24, 14, 243, 235, 25,
  239, 6, 39, 242, 192, 15, 244, 20, 11, 243, 229, 219, 209, 48, 247, 239, 28, 1, 23, 1, 252, 226, 212, 252,
  45, 26, 231, 13, 15, 10, 236, 22, 251, 18, 36, 248, 227, 246, 47, 252, 220, 10, 239, 18, 250, 233, 246, 246,
  2, 18, 18, 11, 13, 15, 216, 48, 219, 23, 227, 7, 198, 7, 33, 254, 18, 235, 19, 16, 252, 7, 230, 236,
  233, 248, 26, 230, 249, 2, 214, 11, 35, 14, 231, 241, 21, 226, 243, 233, 37, 236, 223, 250, 17, 24, 218, 71,
  24, 8, 228, 3, 31, 244, 36, 5, 240, 46, 31, 236, 193, 246, 246, 4, 9, 226, 227, 246, 237, 55, 219, 243,
  236, 10, 0, 19, 253, 11, 246, 1, 232, 15, 0, 215, 238, 250, 21, 246, 16, 234, 43, 214, 44, 217, 14, 44,
  46, 245, 46, 10, 9, 254, 255, 6, 29, 7, 246, 227, 229, 253, 15, 2, 31, 239, 250, 229, 238, 6, 238, 19,
  239, 226, 2, 22, 236, 6, 11, 30, 229, 250, 238, 36, 0, 26, 247, 3, 10, 28, 231, 209, 18, 9, 45, 3,
  37, 27, 29, 15, 40, 4, 236, 0, 223, 233, 33, 235, 234, 12, 236, 252, 3, 232, 15, 10, 54, 2, 9, 53,
  29, 250, 3, 252, 219, 3, 224, 236, 25, 27, 232, 23, 225, 231, 23, 12, 21, 214, 28, 218, 9, 6, 13, 48,
  3, 13, 28, 28, 254, 225, 255, 20, 239, 21, 23, 233, 4, 24, 39, 231, 13, 229, 27, 62, 8, 217, 249, 3,
  34, 51, 36, 250, 244, 3, 244, 12, 63, 240, 3, 14, 2, 24, 3, 231, 13, 251, 217, 13, 241, 24, 12, 2,
  255, 225, 9, 231, 248, 253, 229, 1, 238, 24, 3, 211, 4, 238, 50, 38, 219, 12, 24, 20, 251, 28, 225, 38,
  222, 237, 2, 243, 38, 224, 16, 247, 12, 252, 232, 17, 16, 15, 235, 42, 15, 221, 253, 249, 25, 234, 17, 252,
  13, 242, 15, 68, 18, 245, 251, 32, 2, 27, 242, 10, 53, 4, 11, 231, 251, 50, 244, 1, 250, 222, 247, 240,
  207, 223, 242, 33, 36, 11, 32, 250, 0, 236, 252, 226, 225, 240, 10, 232, 18, 251, 21, 193, 52, 1, 247, 33,
  236, 254, 247, 243, 235, 226, 219, 4, 31, 229, 1, 222, 10, 234, 230, 10, 235, 237, 252, 44, 17, 244, 67, 57,
  37, 253, 14, 6, 247, 0, 205, 216, 243, 1, 25, 13, 254, 234, 0, 4, 245, 25, 19, 242, 211, 19, 129, 1,
  12, 3, 230, 17, 11, 4, 17, 55, 250, 17, 228, 6, 238, 199, 17, 5, 20, 234, 27, 10, 249, 244, 31, 0,
  243, 253, 25, 42, 12, 201, 1, 241, 5, 36, 27, 43, 47, 245, 20, 18, 33, 0, 239, 10, 238, 248, 6, 221,
  31, 227, 36, 11, 250, 8, 217, 252, 21, 231, 202, 239, 13, 32, 242, 215, 217, 26, 240, 231, 236, 8, 17, 27,
  248, 248, 31, 243, 245, 241, 18, 210, 3, 25, 203, 230, 11, 7, 254, 4, 238, 247, 242, 240, 241, 241, 252, 238,
  31, 241, 218, 244, 53, 11, 13, 6, 251, 248, 18, 26, 0, 39, 234, 39, 246, 217, 15, 0, 213, 4, 18, 234,
  215, 244, 19, 221, 235, 10, 246, 24, 63, 244, 251, 9, 1, 1, 250, 13, 4, 10, 251, 221, 206, 235, 38, 215,
  15, 11, 226, 243, 235, 235, 18, 32, 234, 239, 237, 53, 3, 38, 210, 9, 34, 238, 229, 249, 20, 230, 4, 13,
  26, 238, 236, 0, 15, 28, 17, 229, 37, 233, 4, 245, 218, 1, 3, 228, 2, 5, 254, 9, 18, 17, 23, 28,
  14, 62, 244, 231, 250, 245, 0, 226, 246, 17, 3, 31, 254, 246, 250, 243, 12, 254, 47, 220, 255, 232, 65, 250,
  25, 253, 6, 250, 243, 249, 6, 221, 24, 22, 19, 49, 34, 211, 36, 253, 218, 234, 255, 31, 218, 1, 247, 230,
  29, 23, 229, 214, 15, 15, 3, 8, 34, 22, 240, 17, 236, 11, 10, 223, 210, 27, 242, 26, 20, 225, 10, 7,
  228, 251, 219, 61, 184, 14, 248, 234, 243, 23, 250, 19, 1, 244, 8, 239, 231, 255, 207, 255, 28, 0, 15, 0,
  249, 255, 252, 255, 191, 255, 228, 255, 21, 0, 168, 255, 180, 255, 215, 255, 2, 0, 45, 0, 13, 0, 202, 255,
  203, 255, 186, 255, 215, 255, 26, 0, 254, 255, 255, 255, 235, 255, 227, 255, 33, 0, 236, 255, 213, 255, 174, 255,
  213, 255, 247, 255, 1, 0, 244, 255, 99, 107, 25, 59, 90, 90, 127, 85, 71, 68, 89, 72, 70, 89, 97, 64,
  66, 79, 74, 69, 61, 100, 64, 81, 64, 68, 78, 124, 57, 84, 62, 76, 82, 37, 86, 71, 191, 173, 249, 59,
  195, 42, 80, 4, 220, 19, 41, 38, 185, 203, 32, 43, 10, 19, 25, 208, 178, 217, 230, 228, 33, 19, 54, 162,
  129, 61, 53, 220, 210, 222, 31, 51, 24, 206, 200, 46, 57, 227, 45, 55, 247, 246, 45, 238, 199, 54, 74, 63,
  254, 7, 218, 192, 252, 89, 60, 3, 250, 230, 221, 228, 94, 24, 249, 255, 203, 34, 67, 36, 224, 207, 31, 58,
  46, 24, 90, 223, 238, 17, 64, 44, 246, 234, 6, 84, 86, 186, 219, 31, 9, 52, 229, 246, 67, 88, 38, 79,
  209, 239, 199, 16, 54, 67, 73, 27, 236, 236, 226, 45, 108, 96, 252, 203, 47, 90, 0, 197, 15, 33, 251, 0,
  252, 220, 148, 234, 66, 251, 2, 64, 103, 51, 191, 240, 68, 22, 213, 85, 53, 248, 191, 217, 34, 29, 241, 27,
  72, 77, 80, 97, 110, 94, 15, 32, 47, 46, 52, 227, 242, 53, 32, 54, 4, 0, 12, 0, 247, 255, 51, 0,
  13, 0, 255, 255, 7, 0, 255, 255, 233, 255, 237, 255, 15, 0, 33, 0, 4, 0, 253, 255, 12, 0, 14, 0,
  224, 255, 16, 0, 10, 0, 10, 0, 7, 0, 11, 0, 3, 0, 240, 255, 13, 0, 244, 255, 247, 255, 6, 0,
  227, 255, 249, 255, 10, 0, 49, 0, 13, 146, 73, 60, 106, 127, 104, 84, 86, 112, 80, 90, 87, 86, 101, 124,
  113, 97, 79, 105, 112, 86, 103, 92, 89, 88, 88, 116, 107, 105, 121, 117, 100, 83, 85, 101, 17, 90, 14, 60,
  213, 230, 222, 241, 15, 16, 247, 246, 236, 37, 233, 195, 23, 185, 16, 26, 40, 45, 240, 215, 207, 223, 14, 27,
  20, 246, 46, 228, 249, 224, 221, 47, 16, 221, 25, 250, 78, 41, 243, 13, 226, 234, 36, 45, 33, 24, 237, 33,
  210, 239, 242, 253, 241, 241, 22, 4, 155, 12, 53, 20, 235, 30, 223, 11, 49, 225, 230, 160, 21, 4, 237, 241,
  254, 6, 74, 8, 17, 21, 239, 205, 241, 35, 17, 234, 10, 41, 229, 29, 247, 69, 127, 219, 252, 211, 242, 248,
  13, 33, 188, 233, 6, 250, 205, 239, 36, 34, 51, 219, 27, 244, 35, 240, 228, 241, 224, 245, 2, 232, 236, 0,
  34, 40, 30, 22, 63, 252, 7, 240, 31, 209, 248, 236, 197, 20, 48, 255, 62, 17, 245, 22, 249, 41, 220, 25,
  196, 251, 217, 253, 35, 206, 12, 241, 202, 249, 21, 249, 36, 222, 11, 4, 233, 7, 2, 17, 236, 3, 19, 28,
  18, 32, 207, 188, 199, 15, 34, 6, 253, 39, 219, 42, 14, 242, 19, 19, 2, 224, 16, 244, 58, 14, 20, 27,
  6, 30, 247, 250, 34, 222, 248, 241, 2, 17, 249, 209, 241, 24, 17, 12, 20, 232, 233, 254, 204, 244, 154, 245,
  38, 20, 250, 227, 13, 236, 43, 36, 238, 235, 29, 221, 10, 252, 223, 191, 237, 91, 39, 232, 40, 239, 41, 16,
  19, 203, 240, 246, 42, 246, 24, 226, 255, 210, 11, 45, 43, 48, 58, 214, 208, 243, 33, 5, 187, 98, 191, 224,
  234, 2, 17, 65, 31, 31, 255, 50, 23, 9, 31, 25, 7, 252, 241, 3, 198, 32, 74, 39, 229, 7, 4, 34,
  240, 20, 187, 38, 36, 242, 232, 4, 234, 29, 252, 251, 215, 235, 227, 255, 21, 9, 40, 27, 246, 197, 195, 252,
  38, 48, 210, 233, 6, 251, 1, 50, 239, 13, 211, 212, 254, 16, 9, 249, 219, 60, 254, 212, 41, 61, 35, 211,
  31, 249, 57, 35, 45, 255, 35, 244, 242, 221, 6, 83, 194, 22, 33, 252, 25, 38, 0, 18, 244, 184, 194, 16,
  197, 227, 3, 253, 243, 240, 249, 232, 23, 229, 251, 70, 9, 20, 10, 26, 29, 38, 208, 219, 233, 32, 14, 2,
  95, 63, 246, 243, 233, 55, 4, 214, 210, 44, 240, 36, 11, 232, 2, 215, 221, 54, 244, 59, 21, 229, 252, 8,
  33, 4, 229, 41, 237, 253, 13, 243, 69, 158, 29, 252, 221, 238, 39, 218, 222, 234, 240, 49, 234, 39, 45, 236,
  206, 21, 212, 7, 28, 29, 249, 1, 237, 37, 34, 164, 11, 238, 12, 60, 8, 205, 45, 230, 7, 64, 241, 210,
  236, 229, 254, 21, 27, 181, 232, 39, 20, 238, 22, 250, 42, 0, 4, 215, 189, 251, 212, 254, 218, 34, 236, 241,
  219, 50, 215, 25, 24, 43, 196, 255, 35, 6, 31, 240, 27, 234, 253, 244, 6, 24, 246, 254, 15, 14, 31, 20,
  240, 10, 27, 46, 241, 42, 228, 254, 211, 249, 237, 48, 242, 242, 28, 212, 199, 20, 185, 203, 229, 237, 243, 64,
  69, 202, 236, 251, 222, 12, 255, 10, 8, 202, 230, 13, 248, 19, 237, 22, 238, 18, 233, 4, 237, 53, 238, 18,
  0, 73, 4, 180, 100, 10, 38, 57, 207, 232, 225, 22, 54, 222, 224, 152, 24, 222, 110, 38, 72, 34, 22, 20,
  4, 1, 40, 2, 16, 18, 15, 229, 4, 8, 238, 188, 251, 212, 12, 72, 232, 190, 10, 38, 237, 35, 75, 229,
  1, 34, 205, 27, 13, 239, 2, 247, 9, 2, 33, 255, 233, 213, 251, 45, 20, 243, 244, 11, 235, 27, 13, 246,
  221, 7, 247, 243, 225, 34, 36, 220, 230, 15, 14, 253, 242, 232, 226, 0, 220, 250, 2, 16, 233, 223, 244, 20,
  33, 210, 5, 254, 61, 19, 8, 61, 220, 232, 8, 248, 226, 23, 17, 14, 205, 7, 31, 227, 255, 15, 210, 232,
  9, 235, 251, 20, 255, 48, 224, 5, 241, 248, 240, 230, 27, 231, 19, 210, 217, 6, 3, 38, 35, 255, 225, 30,
  240, 1, 242, 45, 233, 228, 225, 36, 232, 11, 9, 26, 34, 245, 227, 230, 219, 233, 252, 38, 232, 16, 43, 34,
  25, 238, 253, 7, 222, 236, 248, 224, 237, 200, 223, 244, 227, 6, 232, 28, 35, 179, 184, 61, 69, 38, 36, 20,
  36, 43, 201, 236, 21, 240, 231, 32, 200, 49, 227, 247, 244, 233, 234, 255, 7, 9, 68, 208, 41, 217, 10, 253,
  7, 238, 33, 2, 206, 244, 242, 200, 153, 11, 239, 4, 9, 42, 21, 104, 206, 3, 83, 12, 250, 153, 34, 33,
  219, 15, 39, 240, 30, 249, 237, 233, 158, 69, 240, 13, 0, 37, 57, 239, 210, 250, 242, 39, 10, 232, 231, 13,
  47, 243, 243, 88, 6, 4, 240, 44, 171, 236, 247, 92, 217, 26, 212, 217, 244, 183, 235, 233, 38, 50, 35, 227,
  24, 34, 205, 6, 15, 216, 35, 206, 229, 16, 85, 231, 235, 6, 9, 247, 31, 6, 26, 41, 232, 226, 33, 182,
  228, 4, 249, 30, 5, 8, 16, 241, 219, 25, 251, 13, 13, 240, 3, 221, 7, 210, 255, 213, 184, 249, 253, 89,
  5, 15, 229, 210, 255, 208, 14, 2, 11, 3, 212, 33, 227, 1, 232, 47, 6, 5, 254, 250, 40, 2, 6, 74,
  198, 220, 19, 205, 211, 18, 205, 245, 251, 38, 244, 15, 194, 208, 252, 219, 239, 41, 208, 9, 255, 227, 196, 245,
  231, 214, 41, 62, 247, 253, 216, 39, 23, 229, 225, 206, 249, 17, 13, 9, 32, 79, 45, 234, 24, 21, 239, 26,
  236, 15, 231, 235, 3, 20, 233, 38, 226, 40, 19, 6, 8, 64, 254, 236, 242, 246, 21, 235, 237, 191, 245, 246,
  17, 246, 1, 27, 31, 9, 245, 218, 15, 31, 245, 189, 25, 204, 234, 233, 214, 248, 8, 18, 23, 3, 22, 221,
  188, 255, 190, 243, 227, 223, 33, 243, 5, 246, 2, 243, 11, 247, 152, 12, 231, 255, 248, 255, 220, 255, 112, 255,
  156, 255, 2, 0, 253, 255, 212, 254, 241, 255, 148, 255, 43, 255, 237, 255, 249, 255, 48, 0, 241, 255, 247, 255,
  215, 255, 240, 255, 168, 255, 49, 0, 56, 0, 240, 255, 25, 0, 215, 255, 176, 255, 180, 255, 141, 255, 200, 255,
  66, 255, 243, 255, 199, 255, 162, 255, 205, 120, 22, 60, 27, 56, 249, 34, 217, 246, 236, 26, 227, 237, 7, 238,
  184, 78, 5, 229, 228, 6, 25, 9, 18, 13, 10, 13, 227, 233, 19, 24, 204, 252, 15, 166, 21, 21, 249, 225,
  33, 159, 90, 223, 239, 213, 228, 6, 230, 226, 230, 244, 17, 34, 255, 223, 236, 41, 229, 240, 240, 221, 7, 1,
  204, 246, 235, 48, 15, 253, 251, 95, 33, 237, 230, 74, 255, 240, 18, 15, 3, 14, 217, 10, 231, 217, 20, 249,
  10, 16, 251, 38, 241, 243, 209, 188, 253, 238, 229, 15, 43, 22, 248, 19, 222, 254, 241, 4, 183, 241, 26, 242,
  242, 211, 7, 226, 201, 233, 224, 16, 95, 35, 7, 249, 254, 220, 13, 2, 196, 233, 25, 175, 233, 168, 236, 36,
  246, 15, 60, 13, 35, 250, 240, 255, 16, 244, 0, 240, 20, 242, 252, 49, 59, 6, 10, 246, 241, 224, 238, 26,
  255, 12, 222, 254, 253, 2, 4, 38, 235, 222, 241, 227, 244, 8, 238, 252, 12, 251, 14, 20, 8, 235, 29, 160,
  47, 250, 245, 255, 25, 11, 249, 74, 180, 3, 17, 7, 234, 249, 26, 13, 9, 245, 24, 196, 50, 227, 26, 20,
  255, 77, 2, 43, 15, 245, 249, 2, 12, 18, 11, 251, 217, 193, 35, 241, 226, 244, 22, 48, 230, 253, 33, 230,
  209, 239, 17, 4, 223, 222, 6, 29, 4, 4, 251, 64, 253, 205, 223, 9, 27, 17, 14, 255, 33, 235, 247, 228,
  234, 198, 254, 194, 220, 10, 43, 202, 245, 36, 233, 249, 46, 50, 21, 254, 46, 250, 49, 228, 243, 254, 26, 17,
  209, 2, 254, 0, 1, 32, 254, 249, 114, 10, 40, 203, 38, 40, 7, 12, 252, 2, 183, 16, 235, 235, 237, 6,
  7, 8, 221, 199, 194, 27, 233, 10, 213, 38, 13, 31, 251, 33, 238, 205, 44, 19, 42, 200, 23, 233, 33, 37,
  209, 170, 72, 230, 247, 233, 232, 253, 51, 173, 26, 75, 3, 46, 19, 212, 225, 219, 249, 2, 3, 220, 223, 252,
  205, 245, 36, 35, 231, 237, 226, 14, 229, 244, 235, 14, 237, 254, 52, 246, 55, 127, 11, 250, 249, 253, 47, 246,
  251, 43, 39, 2, 44, 14, 247, 254, 41, 74, 14, 253, 252, 17, 9, 243, 35, 250, 251, 225, 22, 4, 253, 247,
  233, 9, 250, 22, 22, 36, 223, 226, 45, 25, 231, 247, 235, 238, 16, 99, 205, 14, 29, 27, 248, 216, 10, 7,
  39, 223, 75, 224, 217, 240, 205, 236, 248, 11, 38, 214, 6, 17, 14, 5, 208, 40, 233, 249, 30, 22, 227, 20,
  8, 56, 183, 244, 206, 242, 255, 145, 25, 242, 28, 244, 4, 59, 11, 190, 15, 226, 247, 200, 13, 15, 38, 33,
  26, 252, 19, 11, 23, 22, 27, 223, 29, 36, 234, 255, 240, 248, 243, 52, 27, 77, 230, 56, 28, 35, 230, 11,
  17, 22, 234, 201, 247, 57, 197, 245, 22, 9, 208, 229, 23, 55, 19, 18, 82, 41, 22, 27, 234, 214, 226, 243,
  244, 20, 244, 190, 69, 21, 254, 221, 9, 17, 34, 249, 52, 248, 39, 43, 38, 222, 246, 17, 251, 24, 196, 7,
  26, 253, 7, 8, 234, 0, 208, 19, 240, 1, 186, 36, 25, 34, 227, 33, 39, 55, 227, 34, 7, 204, 24, 246,
  9, 245, 248, 6, 85, 0, 248, 62, 243, 240, 205, 1, 252, 2, 246, 20, 241, 250, 223, 251, 237, 214, 8, 195,
  241, 43, 29, 41, 254, 242, 43, 224, 27, 23, 208, 21, 41, 227, 10, 11, 209, 15, 31, 0, 47, 15, 224, 244,
  250, 5, 182, 15, 35, 242, 252, 37, 3, 218, 32, 14, 246, 239, 23, 5, 245, 17, 223, 253, 16, 9, 228, 52,
  12, 245, 82, 234, 19, 21, 253, 226, 49, 15, 51, 40, 63, 10, 242, 29, 254, 16, 203, 58, 204, 2, 19, 18,
  205, 242, 218, 217, 2, 228, 7, 250, 99, 253, 19, 70, 225, 222, 16, 1, 27, 20, 254, 67, 246, 21, 230, 13,
  2, 25, 218, 223, 71, 228, 3, 218, 2, 1, 63, 255, 59, 19, 243, 231, 40, 249, 3, 4, 228, 13, 45, 219,
  68, 216, 71, 3, 22, 253, 10, 18, 217, 209, 6, 51, 14, 239, 89, 201, 7, 233, 235, 20, 221, 235, 225, 6,
  223, 200, 235, 8, 254, 27, 11, 235, 20, 177, 31, 231, 217, 3, 14, 183, 27, 3, 230, 154, 236, 47, 15, 249,
  74, 32, 9, 6, 188, 20, 11, 179, 16, 44, 16, 231, 187, 242, 13, 233, 17, 209, 22, 48, 31, 10, 16, 249,
  231, 245, 219, 35, 65, 13, 254, 186, 49, 242, 3, 14, 8, 237, 14, 0, 213, 240, 241, 33, 9, 16, 32, 254,
  202, 250, 2, 250, 1, 222, 229, 71, 56, 3, 235, 49, 240, 14, 203, 210, 199, 245, 32, 2, 235, 248, 218, 248,
  218, 241, 9, 8, 231, 227, 44, 236, 0, 13, 42, 9, 229, 215, 219, 16, 230, 180, 40, 8, 4, 37, 10, 232,
  236, 8, 245, 49, 247, 245, 194, 16, 254, 246, 37, 254, 4, 255, 8, 236, 252, 208, 233, 238, 30, 242, 229, 29,
  52, 22, 222, 9, 242, 71, 32, 0, 44, 234, 7, 253, 16, 237, 31, 228, 19, 252, 35, 202, 247, 228, 254, 240,
  24, 244, 232, 122, 23, 242, 20, 253, 251, 221, 224, 207, 249, 62, 188, 221, 21, 255, 243, 255, 253, 8, 10, 239,
  49, 30, 21, 228, 4, 245, 251, 16, 244, 22, 36, 48, 26, 228, 39, 254, 25, 24, 209, 68, 7, 27, 247, 248,
  13, 11, 8, 7, 11, 247, 240, 219, 19, 222, 74, 255, 177, 216, 8, 236, 243, 246, 43, 254, 64, 3, 43, 12,
  220, 205, 18, 43, 9, 8, 220, 7, 251, 243, 226, 13, 16, 164, 58, 27, 235, 228, 238, 32, 255, 234, 236, 70,
  208, 214, 206, 7, 241, 226, 225, 31, 247, 0, 49, 26, 42, 4, 242, 36, 243, 30, 56, 33, 21, 7, 227, 28,
  184, 7, 8, 8, 13, 0, 235, 255, 44, 0, 26, 0, 245, 255, 23, 0, 232, 255, 242, 255, 8, 0, 255, 255,
  45, 0, 43, 0, 226, 255, 60, 0, 247, 255, 63, 0, 7, 0, 206, 255, 9, 0, 238, 255, 205, 255, 56, 0,
  210, 255, 125, 255, 63, 0, 76, 0, 248, 255, 186, 255, 232, 255, 254, 255, 208, 255, 54, 0, 125, 224, 134, 59,
  60, 127, 89, 73, 36, 84, 59, 46, 68, 85, 92, 96, 71, 43, 78, 86, 61, 90, 45, 207, 90, 68, 99, 113,
  62, 86, 60, 65, 108, 56, 58, 75, 156, 230, 17, 60, 228, 200, 194, 214, 252, 13, 28, 40, 220, 189, 56, 59,
  49, 36, 253, 23, 49, 53, 249, 226, 7, 35, 98, 102, 55, 69, 12, 190, 3, 3, 235, 205, 180, 183, 244, 13,
  27, 246, 198, 214, 242, 6, 0, 227, 237, 31, 45, 11, 234, 242, 235, 213, 245, 23, 33, 2, 8, 60, 40, 4,
  89, 57, 4, 21, 37, 236, 222, 250, 210, 181, 55, 29, 197, 220, 1, 236, 232, 21, 43, 8, 228, 247, 243, 196,
  208, 33, 30, 250, 229, 242, 4, 66, 127, 123, 27, 16, 32, 252, 36, 2, 250, 11, 19, 36, 19, 218, 223, 8,
  7, 5, 250, 238, 196, 24, 33, 236, 203, 7, 10, 54, 2, 248, 232, 191, 200, 14, 40, 46, 208, 152, 40, 11,
  188, 251, 204, 182, 214, 246, 234, 229, 64, 57, 28, 29, 252, 198, 228, 13, 14, 253, 8, 21, 45, 50, 38, 253,
  224, 202, 56, 60, 249, 255, 9, 0, 33, 0, 249, 255, 36, 0, 8, 0, 4, 0, 250, 255, 241, 255, 251, 255,
  8, 0, 13, 0, 231, 255, 240, 255, 12, 0, 27, 0, 226, 255, 15, 0, 10, 0, 212, 255, 224, 255, 193, 255,
  237, 255, 20, 0, 4, 0, 27, 0, 39, 0, 70, 0, 232, 255, 243, 255, 221, 255, 222, 255, 53, 30, 82, 60,
  100, 88, 84, 77, 109, 110, 85, 113, 90, 118, 98, 85, 76, 97, 90, 127, 90, 90, 89, 102, 107, 102, 119, 65,
  95, 78, 88, 93, 73, 90, 97, 112, 254, 206, 0, 60, 69, 93, 40, 56, 37, 17, 34, 88, 13, 72, 219, 40,
  5, 51, 55, 244, 252, 235, 32, 19, 167, 226, 31, 13, 45, 24, 237, 171, 204, 36, 252, 205, 238, 187, 226, 182,
  13, 210, 232, 25, 75, 51, 223, 22, 10, 58, 3, 227, 205, 56, 230, 250, 15, 45, 237, 188, 194, 220, 226, 230,
  58, 3, 7, 188, 45, 15, 235, 41, 44, 229, 216, 31, 238, 238, 22, 200, 25, 239, 13, 238, 82, 250, 231, 225,
  61, 217, 223, 2, 55, 248, 219, 12, 214, 249, 3, 29, 232, 236, 242, 17, 28, 251, 219, 38, 242, 237, 218, 212,
  215, 0, 10, 198, 0, 12, 211, 245, 44, 250, 236, 0, 232, 183, 230, 236, 59, 216, 213, 172, 67, 27, 0, 24,
  232, 204, 242, 19, 249, 222, 16, 17, 50, 44, 247, 59, 242, 210, 12, 194, 33, 200, 227, 207, 19, 36, 253, 246,
  210, 52, 199, 46, 231, 222, 38, 18, 20, 31, 214, 200, 215, 1, 56, 35, 239, 5, 1, 209, 64, 232, 251, 238,
  77, 43, 250, 17, 246, 196, 213, 41, 243, 247, 73, 11, 20, 37, 251, 204, 240, 228, 62, 6, 167, 63, 237, 241,
  32, 25, 254, 249, 239, 29, 217, 221, 214, 42, 12, 153, 47, 236, 56, 66, 39, 197, 46, 213, 0, 244, 17, 224,
  249, 4, 2, 236, 233, 35, 240, 27, 39, 21, 10, 119, 237, 58, 228, 39, 215, 235, 15, 223, 198, 214, 249, 209,
  13, 76, 232, 230, 175, 234, 231, 32, 130, 254, 69, 17, 243, 12, 15, 3, 241, 119, 251, 224, 82, 229, 16, 240,
  241, 224, 236, 4, 127, 18, 32, 23, 240, 26, 170, 253, 217, 3, 177, 24, 254, 23, 254, 59, 253, 211, 1, 3,
  44, 236, 245, 225, 248, 234, 2, 253, 222, 49, 15, 8, 239, 217, 4, 239, 235, 9, 54, 42, 54, 78, 16, 13,
  4, 231, 16, 29, 87, 255, 3, 27, 37, 46, 42, 11, 1, 217, 244, 41, 17, 231, 163, 59, 11, 30, 200, 2,
  2, 46, 220, 77, 168, 246, 8, 223, 177, 31, 21, 75, 247, 12, 13, 10, 224, 48, 0, 248, 5, 239, 34, 231,
  198, 188, 27, 225, 99, 255, 96, 5, 0, 242, 1, 239, 28, 23, 249, 216, 186, 240, 30, 13, 221, 255, 16, 202,
  50, 33, 246, 37, 207, 221, 243, 187, 1, 213, 229, 211, 19, 229, 33, 0, 248, 19, 221, 12, 7, 19, 16, 221,
  252, 212, 6, 72, 239, 45, 196, 236, 21, 240, 36, 15, 24, 53, 238, 201, 250, 190, 96, 11, 2, 38, 236, 1,
  250, 39, 253, 86, 241, 225, 23, 237, 245, 110, 1, 55, 39, 219, 36, 250, 44, 203, 251, 29, 18, 15, 0, 240,
  214, 41, 7, 10, 234, 40, 28, 232, 1, 26, 244, 236, 250, 31, 238, 56, 238, 4, 224, 68, 34, 55, 22, 1,
  243, 23, 15, 7, 216, 42, 11, 14, 33, 38, 166, 249, 250, 8, 11, 230, 9, 221, 221, 30, 34, 219, 194, 195,
  206, 207, 19, 205, 13, 20, 2, 53, 5, 247, 37, 135, 211, 179, 233, 237, 39, 42, 41, 21, 25, 33, 246, 52,
  1, 241, 17, 68, 10, 181, 41, 4, 7, 13, 253, 34, 224, 233, 189, 1, 246, 30, 42, 7, 29, 19, 38, 19,
  20, 9, 211, 236, 83, 45, 26, 4, 228, 246, 18, 10, 60, 51, 1, 16, 37, 218, 60, 26, 240, 194, 46, 232,
  17, 204, 6, 17, 59, 12, 221, 207, 40, 13, 11, 243, 58, 215, 232, 25, 3, 246, 220, 49, 203, 238, 18, 36,
  22, 49, 231, 4, 201, 0, 7, 234, 233, 207, 243, 1, 5, 33, 12, 241, 246, 51, 18, 42, 241, 4, 251, 247,
  224, 250, 223, 216, 151, 225, 255, 243, 230, 36, 195, 55, 2, 12, 218, 251, 202, 245, 36, 241, 29, 57, 245, 253,
  69, 24, 238, 250, 235, 5, 33, 12, 224, 200, 254, 28, 24, 211, 232, 255, 247, 252, 192, 247, 205, 66, 38, 40,
  232, 37, 145, 242, 7, 29, 48, 235, 42, 223, 36, 6, 241, 213, 63, 21, 239, 20, 249, 12, 3, 235, 228, 207,
  195, 219, 42, 242, 0, 190, 3, 201, 238, 227, 241, 46, 13, 249, 177, 4, 16, 59, 13, 213, 39, 203, 217, 45,
  57, 214, 20, 68, 252, 176, 14, 7, 17, 205, 15, 227, 242, 220, 215, 217, 233, 229, 11, 246, 19, 69, 233, 223,
  21, 231, 14, 226, 10, 244, 43, 46, 222, 203, 25, 229, 8, 237, 222, 227, 211, 232, 246, 212, 171, 2, 1, 245,
  246, 209, 28, 30, 44, 249, 7, 21, 16, 57, 73, 241, 236, 62, 254, 17, 230, 242, 24, 2, 228, 69, 240, 206,
  251, 227, 17, 13, 244, 231, 194, 169, 2, 255, 25, 46, 30, 44, 4, 190, 16, 18, 11, 243, 231, 50, 217, 219,
  202, 237, 219, 205, 238, 209, 45, 198, 229, 52, 251, 238, 44, 55, 3, 239, 213, 55, 38, 249, 240, 223, 36, 189,
  221, 19, 202, 23, 212, 6, 52, 218, 26, 246, 76, 233, 244, 38, 24, 215, 217, 220, 1, 251, 15, 222, 240, 42,
  20, 3, 49, 56, 250, 203, 238, 172, 9, 245, 216, 251, 233, 32, 241, 189, 23, 246, 250, 57, 5, 8, 45, 226,
  245, 222, 13, 52, 253, 239, 15, 19, 225, 233, 14, 1, 237, 232, 18, 34, 228, 5, 234, 8, 241, 36, 237, 177,
  225, 44, 249, 248, 253, 9, 5, 234, 13, 1, 211, 24, 3, 239, 28, 32, 3, 32, 227, 39, 225, 14, 35, 255,
  0, 243, 184, 235, 254, 30, 1, 13, 249, 3, 36, 35, 59, 2, 11, 254, 243, 254, 113, 12, 240, 239, 28, 23,
  234, 253, 234, 41, 2, 15, 105, 35, 237, 35, 28, 15, 23, 11, 47, 188, 209, 29, 245, 245, 25, 242, 33, 242,
  13, 253, 221, 39, 11, 18, 221, 56, 252, 218, 15, 192, 33, 233, 231, 42, 230, 76, 20, 247, 19, 252, 13, 22,
  24, 3, 210, 1, 135, 255, 119, 255, 1, 0, 67, 0, 209, 255, 106, 255, 222, 255, 197, 255, 22, 255, 218, 255,
  18, 0, 231, 255, 192, 255, 9, 0, 15, 0, 115, 255, 169, 255, 216, 255, 165, 255, 121, 255, 154, 255, 131, 255,
  199, 255, 179, 255, 203, 255, 135, 0, 66, 0, 180, 255, 206, 255, 164, 255, 87, 255, 110, 255, 246, 224, 30, 60,
  30, 241, 207, 41, 49, 16, 18, 6, 0, 236, 218, 241, 232, 25, 252, 203, 236, 211, 33, 37, 66, 8, 237, 38,
  32, 0, 61, 40, 217, 30, 231, 11, 220, 224, 246, 251, 219, 44, 240, 36, 0, 252, 244, 15, 22, 62, 47, 237,
  216, 43, 32, 6, 9, 222, 255, 42, 61, 183, 63, 63, 252, 5, 247, 36, 249, 14, 8, 215, 38, 35, 32, 249,
  201, 236, 21, 241, 0, 20, 201, 215, 247, 244, 10, 50, 254, 245, 233, 53, 246, 180, 244, 255, 254, 37, 58, 223,
  2, 50, 230, 39, 27, 241, 33, 2, 232, 248, 13, 81, 241, 241, 21, 4, 31, 239, 249, 2, 198, 241, 11, 7,
  27, 22, 252, 22, 242, 234, 18, 40, 240, 15, 38, 220, 244, 212, 240, 17, 242, 38, 227, 6, 22, 238, 14, 43,
  14, 212, 64, 222, 243, 218, 13, 9, 254, 5, 225, 228, 18, 249, 1, 222, 237, 43, 251, 254, 234, 233, 33, 251,
  12, 154, 21, 253, 7, 4, 86, 47, 219, 0, 255, 27, 12, 16, 6, 234, 247, 229, 16, 196, 216, 247, 0, 15,
  19, 25, 216, 246, 7, 215, 48, 6, 23, 251, 6, 227, 253, 24, 233, 213, 14, 19, 19, 10, 182, 58, 204, 32,
  193, 26, 10, 240, 250, 40, 225, 10, 6, 56, 26, 4, 16, 203, 37, 9, 28, 62, 31, 19, 204, 238, 227, 251,
  220, 4, 239, 8, 6, 42, 6, 3, 247, 222, 12, 250, 242, 204, 254, 39, 243, 29, 210, 24, 168, 224, 3, 14,
  224, 231, 246, 5, 245, 20, 195, 190, 231, 12, 252, 253, 57, 49, 180, 229, 13, 36, 254, 230, 52, 33, 237, 247,
  7, 9, 18, 24, 53, 228, 205, 4, 248, 64, 21, 3, 17, 209, 187, 209, 82, 11, 23, 17, 21, 16, 251, 224,
  9, 14, 234, 42, 234, 1, 229, 232, 176, 0, 253, 229, 15, 229, 52, 249, 206, 5, 252, 11, 233, 217, 23, 127,
  15, 223, 51, 226, 46, 12, 21, 47, 37, 230, 231, 234, 22, 33, 5, 48, 255, 32, 51, 28, 215, 249, 246, 248,
  217, 39, 250, 206, 238, 31, 9, 35, 20, 243, 189, 247, 63, 38, 20, 237, 194, 72, 238, 35, 254, 246, 216, 252,
  23, 223, 225, 70, 250, 241, 248, 250, 10, 56, 227, 252, 255, 231, 77, 214, 36, 213, 31, 253, 218, 228, 44, 234,
  231, 73, 232, 3, 183, 40, 241, 254, 19, 211, 223, 45, 29, 7, 196, 230, 235, 206, 248, 6, 13, 246, 33, 252,
  251, 4, 51, 22, 37, 225, 52, 226, 61, 229, 253, 8, 225, 2, 21, 254, 27, 20, 2, 25, 237, 237, 212, 229,
  33, 239, 12, 245, 252, 207, 228, 235, 39, 20, 234, 255, 186, 11, 30, 3, 50, 29, 23, 46, 21, 38, 174, 254,
  22, 12, 227, 8, 249, 83, 250, 254, 75, 227, 4, 0, 70, 241, 3, 204, 15, 252, 62, 22, 80, 13, 210, 7,
  227, 228, 28, 241, 20, 31, 248, 233, 250, 236, 9, 213, 235, 240, 25, 32, 251, 221, 239, 6, 244, 23, 224, 35,
  241, 204, 220, 10, 20, 225, 250, 32, 222, 28, 5, 225, 49, 29, 24, 1, 24, 2, 58, 215, 19, 231, 6, 207,
  236, 5, 61, 16, 199, 214, 47, 3, 0, 228, 240, 243, 9, 248, 232, 1, 177, 233, 39, 51, 251, 231, 15, 248,
  14, 49, 253, 228, 244, 238, 54, 251, 216, 249, 8, 21, 224, 69, 12, 222, 198, 17, 226, 19, 1, 44, 222, 31,
  253, 0, 205, 13, 28, 229, 46, 28, 27, 217, 12, 38, 204, 247, 234, 23, 211, 38, 0, 238, 250, 230, 0, 203,
  43, 18, 244, 222, 247, 10, 33, 14, 9, 252, 10, 92, 248, 17, 35, 237, 210, 243, 251, 249, 217, 11, 229, 198,
  225, 16, 12, 14, 29, 224, 237, 63, 254, 74, 27, 32, 1, 0, 37, 226, 219, 47, 17, 250, 238, 21, 17, 225,
  254, 240, 255, 191, 215, 214, 12, 219, 30, 235, 22, 52, 250, 228, 244, 27, 222, 16, 23, 24, 248, 244, 3, 255,
  22, 210, 38, 13, 238, 203, 227, 206, 9, 226, 36, 50, 254, 1, 245, 7, 29, 241, 195, 23, 139, 22, 6, 173,
  227, 247, 14, 232, 7, 244, 200, 224, 34, 44, 33, 51, 224, 231, 247, 255, 43, 67, 25, 87, 254, 6, 211, 249,
  211, 248, 239, 247, 53, 20, 227, 178, 215, 23, 6, 26, 243, 5, 46, 244, 30, 196, 18, 157, 243, 9, 247, 240,
  252, 26, 21, 249, 216, 202, 9, 227, 5, 238, 231, 237, 108, 14, 29, 20, 16, 15, 49, 7, 245, 4, 8, 241,
  39, 3, 254, 186, 29, 26, 21, 4, 224, 231, 21, 243, 233, 243, 247, 30, 7, 5, 57, 236, 42, 230, 1, 241,
  48, 41, 7, 231, 9, 6, 233, 199, 247, 219, 247, 176, 243, 252, 18, 227, 237, 205, 2, 225, 23, 251, 217, 48,
  229, 231, 31, 37, 248, 212, 3, 210, 65, 249, 56, 253, 11, 3, 215, 234, 14, 20, 217, 247, 249, 21, 225, 22,
  20, 46, 46, 41, 7, 230, 20, 208, 60, 63, 249, 223, 15, 207, 225, 30, 21, 233, 32, 222, 14, 237, 46, 10,
  237, 56, 246, 3, 39, 10, 241, 18, 45, 35, 6, 68, 251, 198, 73, 241, 250, 200, 5, 3, 234, 210, 175, 12,
  39, 223, 249, 6, 231, 10, 51, 227, 244, 31, 22, 12, 1, 255, 252, 250, 250, 14, 26, 13, 230, 225, 13, 201,
  252, 51, 213, 247, 48, 242, 254, 53, 12, 229, 8, 178, 6, 221, 244, 201, 247, 82, 2, 30, 4, 230, 21, 1,
  251, 246, 6, 58, 240, 208, 79, 6, 39, 47, 2, 215, 237, 238, 9, 246, 39, 240, 197, 205, 8, 36, 19, 211,
  248, 32, 33, 22, 254, 17, 2, 15, 225, 219, 39, 187, 17, 10, 220, 245, 30, 240, 24, 218, 235, 37, 60, 239,
  12, 6, 251, 218, 40, 249, 218, 5, 234, 238, 228, 217, 12, 15, 217, 238, 184, 255, 41, 0, 24, 0, 44, 0,
  61, 0, 29, 0, 228, 255, 17, 0, 219, 255, 43, 0, 18, 0, 60, 0, 171, 255, 41, 0, 222, 255, 217, 255,
  96, 0, 180, 255, 253, 255, 9, 0, 213, 255, 36, 0, 15, 0, 180, 255, 69, 0, 87, 0, 36, 0, 213, 255,
  11, 0, 27, 0, 254, 255, 4, 0, 40, 198, 160, 59, 104, 98, 83, 69, 74, 68, 67, 71, 90, 97, 92, 110,
  95, 62, 81, 112, 70, 94, 64, 84, 70, 67, 93, 127, 63, 117, 89, 89, 92, 83, 76, 77, 56, 243, 47, 60,
  0, 242, 129, 240, 21, 10, 7, 4, 19, 27, 231, 216, 221, 234, 237, 243, 224, 203, 206, 229, 254, 41, 110, 33,
  20, 219, 233, 57, 224, 228, 14, 27, 34, 28, 21, 252, 248, 61, 237, 243, 229, 218, 25, 20, 0, 1, 250, 224,
  214, 234, 244, 240, 232, 14, 26, 244, 229, 229, 230, 241, 196, 227, 23, 22, 27, 221, 226, 202, 184, 214, 227, 245,
  17, 32, 23, 4, 228, 196, 8, 19, 221, 227, 241, 206, 214, 232, 228, 10, 216, 235, 4, 22, 65, 54, 18, 234,
  228, 226, 0, 253, 241, 223, 202, 215, 238, 233, 221, 205, 205, 231, 255, 243, 190, 0, 5, 248, 224, 239, 17, 4,
  245, 229, 206, 223, 247, 238, 225, 24, 65, 29, 4, 5, 73, 238, 233, 212, 206, 242, 245, 7, 31, 40, 85, 23,
  11, 239, 231, 205, 216, 233, 1, 232, 190, 200, 228, 43, 35, 212, 244, 241, 32, 0, 17, 0, 4, 0, 243, 255,
  114, 0, 14, 0, 243, 255, 251, 255, 5, 0, 3, 0, 4, 0, 235, 255, 224, 255, 216, 255, 25, 0, 2, 0,
  202, 255, 218, 255, 218, 255, 32, 0, 56, 0, 233, 255, 188, 255, 151, 255, 220, 255, 46, 0, 19, 0, 63, 0,
  36, 0, 17, 0, 238, 255, 198, 255, 165, 255, 73, 60, 53, 110, 86, 124, 94, 120, 127, 109, 93, 100, 84, 109,
  76, 87, 80, 88, 88, 72, 110, 106, 106, 93, 112, 81, 103, 105, 92, 82, 92, 87, 105, 87, 52, 41, 94, 60,
  7, 226, 234, 3, 244, 249, 245, 246, 9, 33, 253, 241, 5, 250, 250, 3, 243, 240, 225, 238, 28, 17, 28, 250,
  252, 19, 231, 245, 10, 250, 11, 4, 21, 9, 25, 235, 7, 8, 250, 0, 25, 230, 16, 244, 249, 237, 8, 252,
  249, 4, 228, 235, 249, 6, 12, 240, 226, 41, 35, 230, 42, 234, 243, 246, 19, 166, 29, 29, 249, 40, 250, 231,
  2, 232, 241, 11, 13, 230, 16, 4, 238, 254, 2, 212, 200, 216, 13, 249, 69, 244, 6, 228, 19, 238, 2, 252,
  225, 30, 246, 23, 3, 6, 250, 239, 7, 20, 214, 19, 5, 238, 228, 233, 3, 12, 233, 250, 237, 209, 29, 252,
  248, 252, 25, 241, 4, 229, 8, 242, 5, 27, 29, 228, 15, 214, 21, 15, 19, 37, 6, 240, 231, 9, 12, 25,
  17, 241, 7, 238, 19, 25, 245, 34, 248, 20, 10, 245, 234, 244, 247, 8, 240, 227, 242, 2, 230, 239, 29, 6,
  222, 8, 34, 15, 237, 5, 30, 31, 233, 252, 53, 4, 16, 249, 239, 28, 2, 214, 36, 16, 235, 26, 252, 20,
  1, 5, 42, 230, 1, 241, 254, 233, 33, 253, 23, 232, 250, 38, 28, 11, 3, 14, 5, 233, 5, 44, 205, 8,
  255, 47, 232, 8, 22, 8, 237, 26, 240, 251, 9, 238, 216, 252, 19, 245, 9, 250, 22, 26, 5, 241, 4, 11,
  250, 220, 232, 247, 13, 14, 231, 20, 9, 20, 226, 249, 10, 9, 228, 254, 233, 1, 5, 235, 240, 28, 241, 221,
  248, 2, 15, 18, 12, 252, 17, 7, 228, 248, 23, 4, 222, 10, 37, 252, 235, 250, 34, 5, 5, 35, 241, 1,
  21, 245, 34, 201, 236, 8, 129, 251, 0, 206, 1, 240, 1, 41, 31, 11, 52, 255, 22, 13, 4, 232, 12, 8,
  234, 252, 5, 28, 6, 27, 49, 234, 239, 13, 228, 23, 254, 4, 254, 228, 254, 237, 248, 253, 16, 250, 252, 228,
  5, 20, 246, 8, 10, 235, 234, 249, 253, 3, 12, 23, 240, 1, 13, 41, 27, 227, 12, 21, 231, 246, 184, 225,
  233, 246, 252, 31, 252, 1, 220, 254, 228, 249, 81, 226, 216, 55, 11, 246, 202, 6, 245, 15, 14, 14, 223, 11,
  255, 7, 18, 249, 255, 185, 255, 60, 17, 23, 6, 247, 217, 239, 14, 249, 23, 224, 246, 1, 18, 8, 5, 234,
  247, 249, 214, 52, 238, 12, 244, 61, 242, 17, 254, 233, 6, 6, 40, 243, 2, 251, 34, 243, 243, 2, 14, 14,
  248, 30, 234, 48, 24, 221, 22, 14, 45, 214, 21, 9, 244, 1, 15, 8, 211, 15, 12, 4, 33, 249, 231, 246,
  254, 205, 228, 246, 241, 56, 5, 250, 17, 15, 37, 240, 248, 4, 234, 246, 30, 255, 36, 245, 230, 245, 235, 249,
  29, 20, 250, 251, 30, 239, 231, 186, 23, 241, 241, 34, 21, 243, 14, 219, 10, 22, 191, 217, 23, 41, 253, 253,
  18, 64, 24, 10, 19, 251, 24, 253, 245, 33, 244, 251, 251, 208, 2, 52, 249, 20, 242, 17, 233, 1, 237, 5,
  244, 8, 0, 240, 19, 1, 236, 34, 9, 231, 9, 0, 232, 8, 4, 225, 229, 15, 12, 8, 6, 8, 231, 13,
  248, 242, 32, 246, 2, 249, 37, 13, 248, 250, 253, 11, 28, 238, 9, 18, 45, 245, 28, 230, 7, 23, 29, 11,
  218, 234, 0, 16, 5, 246, 0, 247, 1, 2, 242, 245, 247, 211, 217, 231, 19, 10, 239, 247, 220, 238, 10, 240,
  239, 36, 2, 247, 252, 241, 244, 230, 250, 18, 2, 17, 12, 253, 1, 28, 31, 253, 219, 234, 250, 7, 237, 236,
  241, 245, 235, 243, 17, 5, 231, 245, 251, 22, 246, 0, 231, 210, 235, 240, 21, 6, 224, 228, 35, 1, 7, 15,
  248, 2, 25, 14, 5, 246, 3, 38, 5, 243, 20, 23, 248, 17, 42, 251, 27, 230, 253, 4, 15, 20, 239, 3,
  23, 30, 216, 25, 227, 217, 232, 251, 240, 63, 6, 24, 0, 251, 246, 245, 253, 254, 7, 15, 12, 227, 4, 232,
  30, 231, 2, 9, 228, 244, 250, 43, 0, 8, 16, 32, 241, 16, 65, 246, 247, 37, 229, 46, 250, 4, 12, 4,
  225, 1, 254, 226, 255, 5, 20, 40, 243, 4, 252, 11, 3, 7, 223, 30, 255, 236, 13, 221, 10, 4, 6, 0,
  25, 12, 245, 240, 5, 21, 1, 28, 4, 235, 10, 20, 239, 10, 11, 233, 254, 4, 195, 239, 35, 234, 220, 244,
  18, 244, 14, 0, 52, 222, 12, 30, 248, 218, 25, 244, 226, 18, 0, 36, 36, 242, 8, 244, 17, 1, 32, 15,
  32, 5, 226, 247, 240, 247, 221, 239, 248, 235, 11, 45, 253, 248, 181, 0, 0, 255, 9, 190, 0, 9, 248, 2,
  230, 252, 233, 35, 38, 240, 12, 241, 226, 2, 254, 251, 13, 251, 11, 248, 239, 214, 18, 249, 247, 14, 239, 4,
  248, 34, 16, 13, 222, 15, 28, 26, 9, 234, 250, 251, 12, 17, 216, 228, 2, 7, 11, 250, 10, 227, 206, 11,
  13, 239, 10, 204, 248, 1, 152, 231, 6, 215, 22, 234, 3, 19, 35, 17, 30, 20, 26, 23, 7, 225, 31, 4,
  2, 235, 9, 18, 3, 22, 42, 239, 15, 32, 5, 223, 8, 4, 38, 6, 249, 252, 26, 55, 10, 1, 1, 19,
  19, 1, 19, 14, 208, 11, 14, 250, 27, 241, 19, 253, 1, 23, 244, 12, 246, 244, 250, 12, 253, 13, 249, 249,
  246, 1, 27, 235, 0, 5, 20, 25, 228, 7, 11, 14, 19, 249, 29, 8, 254, 239, 22, 17, 11, 252, 11, 15,
  222, 243, 232, 20, 15, 228, 246, 255, 246, 228, 240, 32, 6, 236, 242, 249, 23, 16, 5, 236, 248, 14, 10, 242,
  241, 247, 14, 252, 247, 230, 2, 243, 243, 17, 18, 49, 253, 7, 79, 19, 235, 24, 247, 57, 243, 3, 14, 11,
  230, 224, 243, 238, 248, 35, 241, 30, 234, 2, 251, 251, 253, 6, 205, 29, 212, 255, 80, 0, 176, 0, 6, 0,
  196, 255, 149, 255, 152, 255, 36, 0, 70, 0, 55, 255, 39, 0, 1, 255, 158, 0, 174, 255, 233, 255, 234, 255,
  8, 0, 177, 255, 137, 255, 181, 255, 212, 255, 235, 255, 137, 255, 25, 0, 22, 255, 212, 254, 208, 255, 12, 0,
  122, 255, 172, 255, 137, 255, 209, 253, 95, 81, 90, 60, 243, 241, 11, 227, 232, 223, 16, 213, 242, 24, 17, 12,
  240, 6, 225, 11, 31, 205, 28, 2, 240, 35, 239, 3, 29, 7, 33, 10, 60, 20, 239, 253, 48, 7, 14, 195,
  254, 223, 252, 238, 215, 14, 12, 27, 252, 23, 253, 3, 230, 36, 238, 249, 24, 30, 248, 239, 0, 198, 33, 240,
  18, 42, 231, 14, 5, 235, 8, 31, 21, 253, 255, 3, 216, 216, 217, 251, 238, 6, 21, 17, 30, 237, 243, 221,
  246, 241, 224, 2, 30, 6, 24, 44, 250, 237, 245, 32, 227, 233, 9, 24, 233, 228, 246, 28, 254, 22, 25, 1,
  254, 46, 249, 8, 10, 25, 246, 4, 250, 229, 10, 252, 247, 221, 235, 224, 197, 204, 8, 41, 242, 27, 234, 19,
  42, 247, 252, 246, 251, 10, 236, 251, 5, 11, 31, 16, 228, 1, 3, 35, 207, 231, 222, 15, 19, 9, 27, 233,
  6, 8, 242, 249, 235, 17, 152, 247, 7, 255, 250, 235, 252, 229, 2, 21, 39, 233, 3, 8, 19, 230, 18, 28,
  250, 245, 254, 228, 1, 32, 33, 13, 18, 18, 48, 240, 223, 241, 20, 1, 254, 8, 236, 250, 229, 19, 11, 10,
  12, 25, 245, 19, 247, 215, 244, 17, 27, 220, 21, 28, 244, 91, 1, 4, 225, 218, 225, 219, 252, 0, 51, 248,
  25, 4, 25, 23, 0, 235, 13, 6, 218, 244, 29, 247, 223, 240, 13, 3, 247, 5, 35, 35, 42, 239, 8, 34,
  227, 250, 235, 24, 44, 251, 43, 250, 12, 240, 248, 230, 233, 250, 235, 252, 230, 3, 242, 17, 14, 242, 250, 17,
  6, 9, 194, 28, 219, 218, 4, 22, 39, 59, 28, 250, 2, 213, 2, 5, 232, 236, 30, 19, 225, 9, 1, 8,
  241, 248, 207, 17, 36, 219, 252, 38, 2, 16, 8, 6, 255, 235, 10, 0, 236, 54, 243, 225, 12, 10, 251, 20,
  29, 236, 1, 251, 253, 216, 249, 25, 7, 35, 250, 5, 8, 189, 17, 29, 224, 240, 16, 245, 2, 248, 219, 30,
  18, 13, 253, 253, 232, 246, 15, 236, 225, 253, 12, 224, 17, 226, 29, 230, 255, 205, 254, 1, 29, 227, 243, 36,
  5, 237, 221, 53, 254, 8, 241, 6, 236, 50, 3, 12, 242, 240, 226, 24, 242, 34, 243, 255, 4, 223, 251, 0,
  6, 17, 14, 21, 240, 216, 230, 16, 24, 21, 204, 255, 222, 37, 7, 47, 155, 232, 23, 84, 249, 229, 6, 255,
  234, 13, 253, 9, 243, 251, 6, 20, 253, 226, 234, 252, 253, 241, 0, 16, 3, 231, 189, 1, 6, 39, 241, 210,
  253, 29, 27, 56, 192, 20, 252, 31, 27, 248, 248, 250, 30, 248, 255, 37, 235, 53, 244, 5, 247, 14, 246, 14,
  4, 5, 221, 3, 11, 51, 34, 2, 2, 255, 224, 44, 45, 6, 240, 226, 16, 27, 247, 230, 12, 6, 187, 211,
  10, 218, 13, 4, 11, 34, 226, 241, 1, 251, 12, 250, 26, 238, 16, 242, 7, 243, 127, 242, 233, 243, 26, 227,
  220, 255, 19, 234, 26, 244, 29, 21, 220, 1, 2, 243, 5, 1, 11, 227, 35, 27, 7, 251, 254, 254, 245, 214,
  254, 212, 234, 2, 252, 33, 242, 42, 6, 37, 233, 2, 1, 20, 246, 5, 26, 220, 11, 4, 243, 19, 18, 25,
  22, 10, 254, 8, 243, 234, 254, 12, 217, 8, 242, 1, 247, 15, 236, 247, 250, 235, 26, 38, 22, 24, 7, 236,
  20, 27, 4, 244, 5, 252, 254, 23, 14, 11, 207, 252, 57, 225, 11, 214, 14, 237, 8, 48, 242, 235, 243, 21,
  224, 224, 15, 6, 39, 247, 16, 26, 10, 240, 232, 252, 7, 247, 7, 17, 255, 226, 218, 250, 17, 8, 1, 252,
  237, 30, 164, 250, 17, 239, 14, 229, 249, 0, 11, 28, 251, 255, 10, 9, 238, 59, 5, 243, 7, 26, 252, 11,
  254, 24, 8, 7, 27, 52, 231, 243, 24, 22, 185, 224, 43, 245, 26, 224, 252, 234, 24, 222, 245, 30, 247, 205,
  251, 9, 9, 247, 12, 242, 21, 251, 253, 44, 38, 6, 245, 5, 4, 252, 209, 210, 26, 7, 48, 15, 219, 32,
  1, 249, 16, 228, 3, 16, 247, 241, 252, 254, 5, 242, 234, 9, 18, 19, 249, 6, 76, 245, 29, 22, 22, 23,
  211, 16, 251, 191, 18, 216, 30, 243, 37, 21, 0, 239, 33, 39, 232, 243, 211, 253, 255, 21, 26, 14, 25, 17,
  21, 10, 38, 32, 250, 74, 8, 6, 185, 190, 219, 237, 18, 238, 230, 225, 232, 241, 248, 7, 239, 232, 11, 240,
  26, 242, 225, 243, 0, 241, 248, 19, 3, 9, 216, 242, 228, 202, 243, 17, 26, 53, 66, 42, 229, 2, 13, 9,
  0, 252, 14, 5, 10, 40, 244, 248, 3, 25, 228, 227, 18, 229, 2, 29, 26, 253, 232, 253, 253, 68, 225, 249,
  203, 251, 217, 12, 241, 250, 225, 242, 235, 223, 30, 14, 252, 237, 249, 253, 25, 240, 231, 240, 27, 255, 0, 247,
  250, 240, 34, 242, 34, 248, 254, 39, 248, 234, 201, 3, 2, 220, 16, 224, 0, 18, 4, 8, 32, 230, 9, 251,
  239, 12, 220, 0, 8, 22, 33, 3, 247, 0, 253, 15, 254, 94, 255, 255, 15, 193, 4, 213, 218, 5, 199, 36,
  35, 38, 254, 9, 244, 249, 244, 23, 19, 231, 47, 248, 21, 233, 11, 254, 248, 226, 7, 203, 251, 32, 241, 12,
  247, 231, 187, 232, 22, 25, 7, 246, 16, 27, 8, 10, 11, 251, 27, 1, 21, 228, 7, 15, 241, 251, 17, 255,
  239, 248, 242, 13, 15, 16, 1, 1, 12, 55, 240, 20, 61, 238, 244, 243, 250, 5, 15, 198, 25, 45, 2, 239,
  13, 228, 251, 3, 13, 58, 20, 210, 203, 218, 252, 253, 5, 199, 24, 239, 45, 47, 235, 39, 29, 22, 11, 29,
  225, 252, 0, 233, 241, 218, 238, 57, 31, 16, 25, 245, 249, 43, 231, 221, 27, 19, 41, 13, 252, 214, 25, 222,
  218, 5, 175, 233, 234, 255, 248, 255, 17, 0, 138, 0, 201, 255, 53, 0, 70, 0, 239, 255, 213, 255, 168, 0,
  53, 0, 12, 0, 238, 255, 86, 0, 236, 255, 253, 255, 16, 0, 204, 255, 12, 0, 30, 0, 232, 255, 17, 0,
  226, 255, 103, 255, 73, 0, 125, 0, 59, 0, 50, 0, 237, 255, 53, 0, 26, 0, 218, 255, 195, 238, 229, 59,
  110, 85, 78, 75, 53, 45, 118, 55, 72, 127, 157, 163, 108, 51, 38, 94, 51, 55, 73, 80, 45, 57, 50, 107,
  47, 68, 87, 93, 102, 29, 105, 78, 62, 116, 125, 59, 63, 217, 62, 195, 34, 150, 197, 188, 129, 196, 161, 145,
  82, 28, 209, 139, 202, 192, 253, 32, 221, 173, 44, 209, 52, 34, 243, 198, 221, 223, 192, 239, 40, 0, 112, 177,
  203, 59, 30, 23, 32, 41, 26, 253, 38, 231, 9, 15, 194, 56, 228, 200, 6, 246, 25, 36, 27, 28, 213, 27,
  67, 29, 229, 71, 240, 220, 50, 25, 35, 236, 75, 183, 23, 95, 219, 185, 121, 82, 86, 220, 251, 24, 71, 189,
  210, 17, 32, 40, 18, 251, 17, 127, 25, 65, 208, 58, 58, 3, 89, 199, 90, 43, 30, 34, 245, 193, 23, 223,
  211, 45, 228, 175, 12, 1, 18, 200, 75, 74, 222, 34, 42, 76, 174, 189, 83, 72, 189, 98, 37, 54, 48, 247,
  43, 238, 166, 255, 71, 0, 27, 0, 67, 0, 6, 0, 1, 0, 123, 0, 248, 255, 17, 0, 228, 255, 11, 0,
  108, 0, 216, 255, 226, 255, 136, 255, 98, 0, 84, 0, 130, 255, 36, 0, 254, 255, 224, 255, 255, 255, 18, 0,
  10, 0, 10, 0, 185, 255, 173, 255, 30, 0, 105, 0, 149, 255, 161, 255, 213, 255, 20, 125, 3, 60, 0, 0,
  255, 2, 253, 20, 0, 233, 253, 255, 0, 3, 3, 0, 255, 1, 254, 3, 2, 253, 1, 2, 0, 254, 3, 2,
  9, 254, 4, 252, 1, 2, 255, 254, 254, 9, 231, 2, 1, 234, 7, 255, 1, 2, 0, 8, 245, 251, 7, 3,
  239, 247, 0, 7, 247, 0, 18, 2, 255, 4, 2, 240, 2, 255, 198, 234, 27, 49, 104, 229, 3, 47, 14, 6,
  236, 31, 225, 47, 25, 35, 174, 248, 215, 31, 217, 185, 21, 237, 217, 54, 14, 230, 11, 47, 230, 219, 74, 28,
  211, 208, 158, 12, 236, 180, 17, 3, 28, 0, 47, 220, 228, 234, 56, 247, 44, 217, 252, 69, 37, 14, 7, 229,
  224, 14, 217, 213, 238, 57, 235, 247, 35, 44, 21, 36, 48, 232, 238, 36, 23, 239, 253, 216, 250, 1, 5, 214,
  8, 37, 9, 222, 14, 244, 237, 235, 249, 19, 243, 218, 57, 2, 180, 19, 236, 28, 102, 235, 39, 52, 6, 246,
  234, 25, 241, 32, 223, 238, 173, 32, 213, 41, 230, 216, 236, 234, 221, 233, 15, 0, 16, 40, 235, 182, 116, 233,
  10, 189, 196, 238, 197, 170, 26, 18, 15, 246, 23, 18, 29, 245, 34, 5, 44, 144, 46, 26, 14, 66, 16, 58,
  39, 0, 248, 208, 243, 127, 248, 246, 54, 31, 0, 46, 58, 229, 241, 252, 34, 241, 246, 212, 250, 240, 15, 229,
  251, 33, 6, 238, 8, 241, 229, 240, 253, 16, 245, 222, 53, 4, 8, 3, 253, 9, 245, 5, 255, 1, 254, 6,
  253, 255, 255, 1, 252, 253, 14, 244, 8, 13, 4, 8, 255, 2, 2, 254, 19, 6, 250, 255, 3, 255, 9, 0,
  253, 7, 245, 0, 254, 2, 253, 2, 253, 255, 254, 2, 251, 253, 9, 247, 10, 9, 7, 7, 255, 1, 5, 3,
  18, 6, 254, 252, 3, 1, 9, 255, 253, 4, 245, 255, 252, 6, 251, 254, 254, 1, 254, 3, 252, 252, 10, 249,
  9, 1, 7, 3, 254, 1, 6, 5, 14, 7, 1, 248, 1, 0, 6, 0, 253, 4, 245, 252, 253, 7, 249, 251,
  0, 2, 255, 4, 255, 253, 12, 252, 7, 253, 5, 2, 252, 1, 2, 4, 11, 5, 5, 249, 253, 254, 255, 0,
  254, 4, 245, 250, 1, 4, 248, 253, 2, 3, 3, 3, 0, 0, 11, 255, 7, 255, 2, 3, 253, 2, 253, 4,
  7, 0, 5, 251, 251, 0, 249, 1, 254, 4, 246, 249, 2, 4, 251, 1, 3, 2, 5, 2, 254, 1, 7, 2,
  8, 255, 4, 4, 2, 3, 3, 2, 4, 253, 4, 252, 253, 6, 249, 1, 254, 4, 248, 248, 255, 4, 252, 2,
  1, 2, 3, 0, 0, 1, 5, 2, 4, 254, 2, 0, 4, 2, 7, 255, 1, 251, 1, 252, 2, 8, 250, 3,
  0, 0, 250, 250, 253, 4, 252, 255, 1, 4, 0, 2, 253, 2, 4, 1, 251, 255, 0, 2, 2, 0, 2, 250,
  3, 251, 2, 0, 5, 10, 250, 3, 1, 250, 253, 1, 255, 3, 251, 253, 0, 4, 254, 1, 253, 2, 4, 255,
  244, 255, 253, 3, 3, 1, 252, 250, 3, 255, 1, 5, 6, 10, 249, 254, 253, 248, 1, 7, 3, 255, 251, 0,
  255, 1, 250, 251, 253, 0, 1, 255, 243, 255, 1, 2, 5, 3, 251, 248, 254, 2, 2, 4, 2, 10, 251, 253,
  249, 250, 6, 6, 5, 247, 252, 3, 1, 0, 247, 250, 254, 255, 255, 1, 249, 3, 3, 253, 5, 2, 250, 252,
  245, 254, 3, 2, 0, 9, 251, 255, 253, 254, 6, 4, 2, 241, 0, 4, 0, 254, 249, 2, 5, 255, 1, 2,
  4, 7, 0, 254, 1, 0, 248, 3, 237, 254, 2, 9, 1, 8, 253, 255, 4, 0, 5, 9, 253, 248, 5, 255,
  250, 252, 0, 9, 8, 254, 1, 1, 4, 9, 255, 251, 249, 252, 249, 6, 236, 0, 1, 10, 1, 8, 1, 2,
  9, 252, 1, 10, 250, 5, 12, 250, 249, 250, 4, 1, 7, 254, 246, 1, 246, 10, 254, 244, 245, 252, 253, 254,
  251, 3, 1, 9, 251, 4, 4, 255, 6, 245, 4, 2, 254, 1, 14, 250, 255, 251, 3, 251, 254, 248, 242, 10,
  246, 7, 253, 244, 245, 2, 1, 251, 2, 249, 1, 5, 253, 250, 4, 250, 255, 249, 8, 248, 255, 243, 10, 251,
  5, 251, 0, 253, 252, 251, 242, 17, 1, 3, 249, 251, 254, 6, 254, 255, 255, 248, 253, 4, 4, 241, 249, 254,
  255, 0, 5, 254, 252, 242, 9, 253, 2, 251, 1, 246, 254, 7, 248, 7, 9, 255, 248, 6, 6, 255, 249, 2,
  254, 8, 248, 5, 5, 236, 252, 4, 2, 5, 11, 252, 2, 247, 7, 254, 2, 3, 2, 248, 6, 10, 243, 2,
  5, 247, 253, 1, 4, 252, 1, 2, 1, 10, 245, 253, 254, 243, 4, 2, 1, 6, 14, 5, 11, 3, 3, 6,
  254, 2, 4, 0, 8, 3, 246, 248, 251, 238, 255, 2, 0, 251, 0, 3, 245, 248, 254, 251, 253, 248, 4, 254,
  0, 0, 13, 2, 9, 13, 250, 11, 2, 0, 0, 5, 5, 7, 251, 249, 246, 238, 250, 250, 4, 250, 12, 1,
  247, 244, 251, 253, 250, 245, 29, 0, 32, 0, 242, 0, 36, 255, 30, 0, 178, 0, 82, 255, 235, 255, 159, 0,
  137, 0, 111, 0, 91, 0, 65, 0, 47, 0, 49, 0, 44, 0, 13, 0, 245, 255, 233, 255, 222, 255, 212, 255,
  218, 255, 226, 255, 227, 255, 178, 255, 179, 255, 165, 255, 134, 255, 162, 242, 207, 179, 5, 85, 33, 166
};
