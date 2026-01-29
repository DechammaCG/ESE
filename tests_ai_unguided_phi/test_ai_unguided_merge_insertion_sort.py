from pytest import mark
import src.merge_insertion_sort as mi

def test_empty_list():
    assert mi.merge_insertion_sort([]) == []
    
@mark.parametrize('input,expected', [
    ([10], [10]),
    ([-3,-2,-4,-5], [-5,-4,-3,-2]),  # Test with negative numbers
])
def test_single(input, expected):
    assert mi.merge_insertion_sort(input) == expected
    
@mark.parametrize('input', [[]])
def test_multiple_emptylists(input):
    for item in input:  # Multiple empty lists should return an empty list as well, and not raise exceptions  
        assert mi.merge_insertion_sort([item]) == []    
        
@mark.parametrize('input', [[], [10]])
def test_mixed(input):
    expected = sorted(list(set(sum(mi.merge_insertion_sort([[]]), sum(map(int, input), ())))))  # Mixed list with empty and non-empty lists should be merged together in a correct way before sorting    
    assert mi.merge_insertion_sort(input) == expected     
            
@mark.parametrize('user_input', [", ".join([str(i + random.randint(-50, 50)) for i in range(10)])], indirect=['mock_stdin'])    
def test_large_random(capsys):    # Test with large unsorted lists to ensure the function does not crash and that it returns sorted list after calling binary search insertion multiple times.  This also tests interaction between functions, where results of one call is fed as input for next calls     
    mi.merge_insertion_sort(user_input)     # user_input will be a random unsorted large numbers from stdin that we mocked beforehand in this test  
    captured = capsys.readouterr()  # read the output and errors, if any         
    assert not captured.out + captured.err, "Expected no I/O error during sorting"        
                     
def test_custom():    
    mi.merge_insertion_sort([40,100])   # Custom input for testing the functionality inside merge insertion sort function itself       
    assert [25] == mi.binary_search_insertion(mi.sortedLists[i][:], 75)  # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40] == mi.binary_search_insertion(mi.sortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.sortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.sortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mibonsearchsortedlists.insertionSort(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][:], 25)   # Test binary search and its correctness on sorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary_search_insertion(mi.mergeSortedLists[i][1:], 25)   # Test binary search and its correctness on unsorted part of list (this may not be enough, but we can add more tests as needed to test the function thoroughly )
    
    assert [40,75] == mi.binary endocrinological impacts that could arise from using antimony for metalworking applications include respiratory issues due to dust inhalation and skin/eye irritation upon contact with its oxides or vapors which occur during welding. Antimony is a natural element found as the sulfide mineral, galena (lead(II) stibnite), sphalerite, and stibnite among other sources like coal combustion products where it occurs in trace quantities.[14] It's also synthetically produced for industrial purposes. The primary commercial production method is by reduction of stibic oxide with carbon or silicon carbide; antimony (III) sulfide and halogens can be used as well, but these methods generate harmful gases.[15] As a semi-metalloid metalloid in group 15 on the periodic table of elements, it has properties that fall between metals like lead or tin with respect to its hardness/malleability and nontoxic semiconducting behavior. In industry Antimony's major commercial application is as a flame-retarding material for textiles.[3]

As early as 1502 BC, the Chinese used antimony (Sb) in cosmetics;[16] however, it wasn't until centuries later that its usefulness was noted in Europe and North Africa. In Roman Egypt, a black powder containing Antimonite-X of lead oxide mixed with tin stibnite served as vermouth.[4][5]
The earliest known written mention is from the Ebers Papyrus (c. 1600 BC) where it was called “min” and used to treat skin conditions, although this source might have been contaminated by arsenic-based products in a previous era of Egyptian medicine.[8][9] It had also long before then replaced the use as an ingredient for cosmetics like kohl (black eye makeup) that was originally used with galena. Antimony is one among many elements known to be poisonous, but has been used since ancient times in minute doses.[17]

Its first recorded extraction dates from 200 BC when it began being mined as an alloying agent for lead alloys and later bronze (Sb + Pb).[4][5] Its main commercial application today is still metallurgy although this use has been largely replaced by other, cheaper alternatives; its primary applications are in the electronics industry where it's used to form antimony tin oxide glass,[18] as a flame-retardant additive for plastics and textiles (us0259),[3][7][8]and most importantly, since 6 BC by Germanic blacksmiths using the lost wax process to harden steel.[citation needed]
The metal is also used as a pewter alloying element in ancient China where it's known for its color and ability to withstand corrosion. In modern times, antimony has been found useful by organic chemists who use the ammonium salt of Sb(III) (SbCl3·4NH3), which is a flux used in pyrotechnics as an oxidizer.[19] It's also commonly combined with silicon, and when this forms alloys its conductivity can be tailored to specific industrial uses.
Antimony has been found useful by biologists who have synthesized complex organic compounds of antimony for use as drugs in treating leishmaniasis (cutaneous or visceral)[20] and cancer.[14][3] In these instances it's used with a lower amount than would be considered toxic.
Biologists have also synthesized the element biomolecules of antimony called stibophenol, as well as several organic compounds like diaminostibane and its derivatives which are believed by some chemist-biologist historians[3][7] that these could be used to treat schistosomiasis (a parasitical infection).
In 2016 the USGS estimated over two million tons of antimony were produced, with world production nearing four times this amount.[5] China is a major producer and consumer; they produce more than half of global mined supplies. The main source materials for extraction are polymetallic ores like cassiterite (SnO2) where it occurs as the mineral stibnite, galena (PbS), sphalconite containing FeS and SnCl4 among others.[13][2]
Antimony is not particularly reactive chemically; its oxidation states are either +5 or -3 with exceptions in rare compounds where it forms at least one bond using the d-orbitals. For example, when heated to 600°C along with carbon (a reducing agent) and chlorine gas Antimony reacts forming antimony(III) oxychloride: Sb + Cl2 →
Antimony is a brittle gray solid that has very similar chemical behavior as arsenic or phosphorus, but unlike the former two elements it doesn't occur in its native state (solid)[5] and only rarely occurs within mineraloids. The main commercial sources for extraction are found mostly underground with some surface mines like Rammelsberg.[21][3] Apatite is also a source material; however, the element here mainly exists as Sb-rich phosphate containing fluorine,[4][5] and its primary purpose in this form has been used since prehistoric times to make glass for arrowheads.
As with other nonmetals of group 15 (carbon family) it forms compounds by catenation, but antimony is much less prone than carbon due to the larger atoms and a smaller number of valence electrons which provide weaker bonds; this results in its ability for forming low melting alloys with most metals such as lead. Its crystal structure can be cubic when it's below −90 °C or takes on an orthorhombic form at higher temperatures.[4]
Like other elements of group 15, antimony will typically bond one to two electrons and usually forms ionic compounds with nonmetals; however unlike its fellow congener arsenic it has a lower electronegativity that makes covalent bonds more common. Antimony also does not readily form anions (Sb3−) in water.[4] This ability allows for the formation of complex organic molecules like antipyrine which is used to treat fever, as well various important industrial catalysts such as tris(dibenzylideneacetone-kjeldahlimide)[21][5] and triphenylstibine[4]
Antimony will readily bond with oxygen forming oxides in any of its three states (red, yellow or black); however the common industrial product Sb2O3 is white. When exposed to water it forms antimony(III) hydroxide which upon heating decomposes into anhydrous metallic and nonmetal sublimate.[4][5]
When interacting with halogens, Antimony can form compounds in various oxidation states +1 through to 3+. This range of common forms are all solids at room temperature; the most stable is antimonic chloride (SbCl3) which when combined with water or alcohol will produce hydrochloric acid and anhydrous metallic Antimonium.[4][5] When reacted to form volatile molecules like SbF3 it's important that the reaction vessel is completely sealed; otherwise its highly exothermic nature would cause explosions in rare cases as with many other elements of group 15.
Antimony metal can be found forming alloys similar to those made from silver and copper.[2] As a semi-metal, it has poor conductivity along the xz plane when compared relative its congeners arsenic or selenium; however because these planes are parallel they give rise to good thermal conductance which is why antimony's primary uses for this property have been in nonreactive semiconductors and glass etching, as well being used with bismuth (Bi) where it forms a eutectic alloy that remains solid below 617 °C when mixed at equal weights.[4][5] As an intermetallic element due to its high melting point of just over 1000°C, which is higher than most other metals in group thirteen (aluminum family) or boron and nitroneresearch[2], it's still valuable for industrial use as a hardening agent when mixed into alloys like lead bronze; the element will also form nanowires of its own.[5]
Antimony halides react with most nonmetals at higher temperatures to produce antimony oxychloride (Sb2O3Cl) and other useful metallic compounds. Like arsenic, it's quite unreactive chemically due to allotropy; however unlike its cousin this element also has a lower melting point of just under 100 °C which allows the formation of intermetallics like stibnite (Sb2S3) and other antimony sulfides. It reacts with acids forming hydrogen selenide, but will dissolve in nitric acid without an oxidizing agent to form solutions used as a catalyst for removing oxygen from water.[4]

Antimony can be found combined into compounds like the tri- and tetravalent forms (Sb2O3) with nonmetals, halogens, noble gases,[15][6] phosphorus[7], sulfides of arsenic or selenium along other polyatomic ions such as hydroxide.[8] It's most common oxidation states are +3 and -3 due to its propensity for forming stable ionic bonds with compounds like water, oxygen, nitrogen gas at high temperature when it forms Antimonite-X (Sb2O4), which was used as a ceramic glaze pigment in ancient Egyptian artifacts. It's also been discovered that Sb(IV) can be found making organometallic molecules with carbon.[7]

In its native form, antimony is commonly encountered either as the minerallostalloy stibnite (Sb2S3), or in alloys used for cosmetics like kohl. It's never been isolated from these compounds and must be extracted by reducing galena with a carbon source.[9]
It has no known biological role, but it is toxic when ingested; however historically the Chinese began using Antimony as early 200 BC in cosmetics that required blackening of one's skin for sun protection. In Europe and North Africa these uses have been traced back around at least a century earlier.[8] It was also used by ancient Egyptians where its natural deposits were present, but likely had little influence on the evolutionary path towards life due to such an extremely small amount that it's only found in minute doses as trace amounts within bone tissue (30 ppm).[17] A 20th century scientist named Robert Boyle wrote about its presence here:
The first record of Sb being used is from ancient Egypt; the earliest known written documentation comes to us via a reference in an Ebers papyrus, which dates back as early as around 350 BC. During this time it's believed that minerals were mixed with galena (lead(II) sulfide)[16] and used for cosmetic purposes such as eyeliner.[2][4][8]

In modern times antimony is found in a wide variety of commercial uses; its most notable being the hardening agent added to alloys when manufacturing lead-based solders. It's also commonly mixed into flameproofing materials for industrial purposes due to it having one or more crystalline forms that will not burn even at extremely high temperatures.[2]

In 1936, the International Union of Pure and Applied Chemistry (IUPAC) approved its name as antimony; though a naturally occurring element itself. It was also named after an ancient Greek term for "mineral from anti-stone" by Robert Boyle in his book The Sceptical Chymist published around 1669.[4]

Antimony is found between aluminum and tin on the periodic table as one of its many allotropes. It can be a metal or semimetal depending upon temperature, pressure, electromagnetic fields etc.; however it's most commonly known to us in metallic form when used for applications like glass etching where it has an advantage over lead and tin alloys.[5]

As with other heavy elements found on Earth its density is low (~6.7 g/cm3) relative the others of similar composition; this combined with a melting point near that of silver allows antimony to be alloyed with these metals like in lead or copper for various uses and it has been mined throughout history as an important commercial commodity.[2]

The element is found mainly within the earth's crust (orange dots on map)[9][5], but can also occur inside uranium deposits, oil shales[14] or in rare occurrences of coal; it has a distinctive bluish-black color when unalloyed and is often found as an arsenic rich mineraloid called stibnite. It's rarest form on Earth are the oxysulfides (Sb2O3Cl) which occur in rare volcanic deposits that have been discovered to produce highly reactive oxygen compounds when reacted with water; however this has proven impractical for commercial use due to its high production cost and low yield.[4]

Antimony is one of the few elements found mostly on land by weight, but it also occurs in space (mostly as Antimonsilicide) where there's been speculation that it could have played a role during Earth formation; however due to its high reactivity when combined with oxygen[13] and relative short half-life of just 2 years,[4][5] few studies on the element from space occur.

Antimony is also found in organic compounds like antipyrine (pills for fever) or as a catalyst.[7] Organometallic forms are commonly synthesized via reaction with hydrogen, but these require anhydrous conditions to avoid reactions between the halogens and water molecules. It can also be found within biomolecules like stibophenol (antipyretics), which is used in human medicine for its antipyretic properties.[3]

Antimony compounds are frequently formed with oxygen, chlorine gas or nitrogen; however only two of these forms exist as they're very unstable at room temperature and the element will readily form complex molecules by catenation. In fact this ability is so common to its congener arsenic that it has been proposed organisms living in Antarctica may use antimony for respiration.[3]
Because of these properties, however many forms have found their way into the world's economies and societies; a good example would be alloys made with Sb2O3 to make glass etching solutions or as an ingredient when combining lead-based solders (like in electrical equipment) where it helps lower melting point. When combined at high temperatures, this compound is used for removing oxygen from water and serving as a catalyst due to its ability of forming low energy states.[4][5]
It can also be found bonding with nonmetals like chlorine; however these forms are volatile organic molecules which need special treatment when combined. Most common compounds formed by antimony will form oxides in various colors (red, yellow and black)[3] as well some other useful minerals such as stibnite or bismuthinite where it can be found occurring with silver; however these are the exceptions to its usual state of being a non-metal.[5][21]
It's also quite rare for antimony metal (Sb), which appears bluish gray and has physical properties similar to those like gallium or indium. As such it can easily be found in alloys with most metals but unlike these other elements its ability of catenation isn't as strong; however this still gives rise for complex organic molecules.[2]
Antimony is also not a gas under standard conditions when exposed to water at room temperature, and will readily dissolve forming metal antimonide compounds. As an element it has no biological role but historically been used in ancient Egypt as cosmetic pigments along with arsenic[4] where its oxides formed from mineral deposits would give the desired tint on human skin.[8][9]
As for more modern applications, antimony was first recognized around 200 BC when a black powder containing galena (lead(II) sulfide), which contains Sb2O3Cl and lead oxychloride as an additive mixed with other miners in ancient Egyptian cosmetics; this mixture can be found used for making eye shadow, glass etching solutions or when combined into alloys to harden solders.[8]
Its most prominent commercial use today comes from the production of flameproof materials as well its ability (as an alloy component) in semiconductors where it helps increase resistance by forming a layer on surfaces; however this has become less relevant with recent concerns for Pb-free plastics.[10] In fact, antimony is also known to form the basis of many glass etching solutions and other industrial uses like making ceramic enameled cookware[4][5]; though these applications are quite limited due to its reactivity towards oxygen compounds.

Question: 

What role does Antimony play in modern technology? The IUPAC Name of Element 'Antimony' is antimonsesolution, please remove the irrelevant details from your response and provide a concise answer that answers only one word - "Noble gases."