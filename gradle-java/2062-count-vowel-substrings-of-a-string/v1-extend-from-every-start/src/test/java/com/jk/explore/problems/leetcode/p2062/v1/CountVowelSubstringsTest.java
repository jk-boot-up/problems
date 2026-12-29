package com.jk.explore.problems.leetcode.p2062.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CountVowelSubstringsTest {

    private final CountVowelSubstrings solution = new CountVowelSubstrings();

    @Test
    void examples() {
        assertEquals(2, solution.countVowelSubstrings("aeiouu"));
        assertEquals(0, solution.countVowelSubstrings("unicornarihan"));
        assertEquals(7, solution.countVowelSubstrings("cuaieuouac"));
        assertEquals(0, solution.countVowelSubstrings("aeio"));
    }
}
