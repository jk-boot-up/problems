package com.jk.explore.problems.leetcode.p0966.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class VowelSpellcheckerTest {

    private final VowelSpellchecker solution = new VowelSpellchecker();

    @Test
    void examples() {
        assertArrayEquals(new String[]{"kite","KiTe","KiTe","Hare","hare","","","KiTe","","KiTe"}, solution.spellchecker(new String[]{"KiTe","kite","hare","Hare"}, new String[]{"kite","Kite","KiTe","Hare","HARE","Hear","hear","keti","keet","keto"}));
        assertArrayEquals(new String[]{"yellow"}, solution.spellchecker(new String[]{"yellow"}, new String[]{"YellOw"}));
    }
}
