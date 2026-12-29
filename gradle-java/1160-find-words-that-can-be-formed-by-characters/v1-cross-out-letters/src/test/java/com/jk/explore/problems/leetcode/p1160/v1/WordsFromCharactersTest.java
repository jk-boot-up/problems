package com.jk.explore.problems.leetcode.p1160.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class WordsFromCharactersTest {

    private final WordsFromCharacters solution = new WordsFromCharacters();

    @Test
    void examples() {
        assertEquals(6, solution.countCharacters(new String[]{"cat","bt","hat","tree"}, "atach"));
        assertEquals(10, solution.countCharacters(new String[]{"hello","world","leetcode"}, "welldonehoneyr"));
        assertEquals(0, solution.countCharacters(new String[]{"aa"}, "a"));
    }
}
