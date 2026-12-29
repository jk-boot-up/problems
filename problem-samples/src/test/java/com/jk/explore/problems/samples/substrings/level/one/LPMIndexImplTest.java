package com.jk.explore.problems.samples.substrings.level.one;

import org.junit.jupiter.api.Test;

import java.util.Arrays;

public class LPMIndexImplTest {

    @Test
    public void lpm() {
        LPMIndexImpl cut = new LPMIndexImpl();
        int[] results = cut.getLPMIndexArray("ABABAC");
        System.out.println(results);
        Arrays.stream(results).forEach(System.out::println);
    }

    @Test
    public void lpmValues() {
        org.junit.jupiter.api.Assertions.assertArrayEquals(new int[] {0, 0, 0, 1, 2, 3, 0}, new LPMIndexImpl().getLPMIndexArray("ABABAC"));
    }
}
