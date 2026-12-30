package com.jk.explore.problems.leetcode.p0916.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class UniversalWordsTest {

    private final UniversalWords solution = new UniversalWords();

    @Test
    void examples() {
        assertEquals(List.of("facebook", "google", "leetcode"), solution.wordSubsets(new String[]{"amazon","apple","facebook","google","leetcode"}, new String[]{"e","o"}));
        assertEquals(List.of("leetcode"), solution.wordSubsets(new String[]{"amazon","apple","facebook","google","leetcode"}, new String[]{"lc","eo"}));
        assertEquals(List.of("cccbb"), solution.wordSubsets(new String[]{"acaac","cccbb","aacbb","caacc","bcbbb"}, new String[]{"c","cc","b"}));
    }
}
