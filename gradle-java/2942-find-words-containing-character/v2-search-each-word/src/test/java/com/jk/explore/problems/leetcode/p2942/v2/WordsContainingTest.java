package com.jk.explore.problems.leetcode.p2942.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class WordsContainingTest {

    private final WordsContaining solution = new WordsContaining();

    @Test
    void examples() {
        assertEquals(List.of(0, 1), solution.findWordsContaining(new String[]{"leet","code"}, 'e'));
        assertEquals(List.of(0, 2), solution.findWordsContaining(new String[]{"abc","bcd","aaaa","cbc"}, 'a'));
        assertEquals(List.of(), solution.findWordsContaining(new String[]{"abc","bcd","aaaa","cbc"}, 'z'));
    }
}
