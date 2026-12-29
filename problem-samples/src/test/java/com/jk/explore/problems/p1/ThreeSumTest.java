package com.jk.explore.problems.p1;

import org.junit.jupiter.api.Test;

import java.util.*;
import java.util.stream.Collectors;

import static org.junit.jupiter.api.Assertions.*;

public class ThreeSumTest {

    @Test
    public void findTripletIndices() {
        int[] numbers = {-1, 0, 1, 2, -1, -4};
        Set<ThreeSum.Triplet> triplets = new ThreeSum().findTripletIndices(numbers);
        assertEquals(Arrays.asList(Arrays.asList(-1, -1, 2), Arrays.asList(-1, 0, 1)), values(triplets));
        for(ThreeSum.Triplet triplet : triplets) {
            Set<Integer> indices = new HashSet<>();
            for(ThreeSum.IndexedNumber number : triplet.getTriplet()) {
                assertEquals(numbers[number.getIndex()], number.getNumber());
                indices.add(number.getIndex());
            }
            assertEquals(3, indices.size());
        }
    }

    @Test
    public void duplicatesAndNoSolution() {
        assertEquals(Collections.singletonList(Arrays.asList(0, 0, 0)), values(new ThreeSum().findTripletIndices(new int[] {0, 0, 0, 0})));
        assertTrue(new ThreeSum().findTripletIndices(new int[] {0, 1, 1}).isEmpty());
        assertTrue(new ThreeSum().findTripletIndices(null).isEmpty());
    }

    private List<List<Integer>> values(Set<ThreeSum.Triplet> triplets) {
        return triplets.stream().map(t -> t.getTriplet().stream().map(ThreeSum.IndexedNumber::getNumber)
                .collect(Collectors.toList())).collect(Collectors.toList());
    }
}
