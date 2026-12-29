package com.jk.explore.problems.leetcode.p0819.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MostCommonWordTest {

    private final MostCommonWord solution = new MostCommonWord();

    @Test
    void examples() {
        assertEquals("ball", solution.mostCommonWord("Bob hit a ball, the hit BALL flew far after it was hit.", new String[]{"hit"}));
        assertEquals("a", solution.mostCommonWord("a.", new String[]{}));
        assertEquals("b", solution.mostCommonWord("a, a, a, a, b,b,b,c, c", new String[]{"a"}));
    }
}
