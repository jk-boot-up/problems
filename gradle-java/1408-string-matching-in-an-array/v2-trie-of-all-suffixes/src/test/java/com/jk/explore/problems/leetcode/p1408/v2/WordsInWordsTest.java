package com.jk.explore.problems.leetcode.p1408.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class WordsInWordsTest {

    private final WordsInWords solution = new WordsInWords();

    @Test
    void examples() {
        assertEquals(List.of("as", "hero"), solution.stringMatching(new String[]{"mass","as","hero","superhero"}));
        assertEquals(List.of("et", "code"), solution.stringMatching(new String[]{"leetcode","et","code"}));
        assertEquals(List.of(), solution.stringMatching(new String[]{"blue","green","bu"}));
    }
}
