# Devirtualized pseudocode — chain bdll_1803b85fa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b85fa` |
| seed | `0x5eadffea34f653b1` |
| insns_emulated | `876` |
| expected_insns | `784` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 774 |
| raw mem_writes | 1097 |
| stmts after lifting | 1871 |
| constant-only writes before fold | 1069 |
| constant-only writes after fold  | 1069 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 457 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2826 - v2820)
    t2 = (v3225 - v2962)
    t3 = (v2824 - v3713)
    t4 = (v3715 - v3742)
    t5 = (v3757 + v3749)
    t6 = (v3742 + v3713)
    t7 = (v3771 + v3767)
    t8 = (v3802 ^ v3798)
    t9 = (v3804 * v3798)
   t10 = (v3815 >> 0x3c)
   t11 = (v3824 >> 0x20)
   t12 = (v3826 >> (zext<64>(extract<7:0>(v3817)) & 0x3f))
   t13 = (v3842 ^ v3840)
   t14 = (v3846 * v3840)
   t15 = (v3857 >> 0x3c)
   t16 = (v3866 >> 0x20)
   t17 = (v3868 >> (zext<64>(extract<7:0>(v3859)) & 0x3f))
   t18 = (v3833 ^ v3811)
   t19 = (v3882 * v3798)
   t20 = (v3875 ^ v3853)
   t21 = (v3893 * v3840)
   t22 = (v3889 ^ v3900)
   t23 = (v3911 + v3904)
   t24 = (v3923 ^ v3921)
   t25 = (v3925 * v3921)
   t26 = (v3936 >> 0x3c)
   t27 = (v3945 >> 0x20)
   t28 = (v3947 >> (zext<64>(extract<7:0>(v3938)) & 0x3f))
   t29 = (v3954 ^ v3932)
   t30 = (v3961 * v3921)
   t31 = (v3968 ^ v3900)
   t32 = (v3979 ^ v3972)
   t33 = (v3990 ^ v3988)
   t34 = (v3992 * v3988)
   t35 = (v4003 >> 0x3c)
   t36 = (v4012 >> 0x20)
   t37 = (v4014 >> (zext<64>(extract<7:0>(v4005)) & 0x3f))
   t38 = (v4021 ^ v3999)
   t39 = (v4028 * v3988)
   t40 = (v4035 ^ v3900)
   t41 = (v4046 ^ v4039)
   t42 = (v4048 | v3981)
   t43 = concat(0x0, ((v4090 == 1) ? 0x1 : 0x0))
   t44 = (v4096 ^ v4094)
   t45 = (v4098 * v4094)
   t46 = (v4109 >> 0x3c)
   t47 = (v4118 >> 0x20)
   t48 = (v4120 >> (zext<64>(extract<7:0>(v4111)) & 0x3f))
   t49 = (v4127 ^ v4105)
   t50 = (v4149 * v4094)
   t51 = (v4156 ^ v3900)
   t52 = concat(0x0, ((v4182 == 1) ? 0x1 : 0x0))
   t53 = (v4192 ^ v4188)
   t54 = (v4194 * v4188)
   t55 = (v4205 >> 0x3c)
   t56 = (v4214 >> 0x20)
   t57 = (v4216 >> (zext<64>(extract<7:0>(v4207)) & 0x3f))
   t58 = zext<?>(v4230)
   t59 = (v4223 ^ v4201)
   t60 = (v4251 * v4188)
   t61 = (v4264 ^ v4262)
   t62 = (v4266 * v4262)
   t63 = (v4277 >> 0x3c)
   t64 = (v4286 >> 0x20)
   t65 = (v4288 >> (zext<64>(extract<7:0>(v4279)) & 0x3f))
   t66 = (v4295 ^ v4273)
   t67 = (v4302 * v4262)
   t68 = (v4258 ^ v4309)
   t69 = (v4320 ^ v4313)
   t70 = (v4331 ^ v4329)
   t71 = (v4333 * v4329)
   t72 = (v4344 >> 0x3c)
   t73 = (v4353 >> 0x20)
   t74 = (v4355 >> (zext<64>(extract<7:0>(v4346)) & 0x3f))
   t75 = (v4362 ^ v4340)
   t76 = (v4369 * v4329)
   t77 = (v4376 ^ v4309)
   t78 = (v4389 ^ v4387)
   t79 = (v4391 * v4387)
   t80 = (v4402 >> 0x3c)
   t81 = (v4411 >> 0x20)
   t82 = (v4413 >> (zext<64>(extract<7:0>(v4404)) & 0x3f))
   t83 = (v4427 ^ v4380)
   t84 = (v4429 | v4322)
   t85 = (v4420 ^ v4398)
   t86 = (v4443 * v4387)
   t87 = (v4450 ^ v4309)
   t88 = (v4461 ^ v4454)
   t89 = (v3913 * v4238)
   t90 = (v4496 - v4470)
   t91 = (v4463 | v4436)
   t92 = concat(0x0, ((v4522 == 1) ? 0x1 : 0x0))
   t93 = (v4190 ^ v4528)
   t94 = (v4530 * v4528)
   t95 = (v4541 >> 0x3c)
   t96 = (v4550 >> 0x20)
   t97 = (v4552 >> (zext<64>(extract<7:0>(v4543)) & 0x3f))
   t98 = (v4559 ^ v4537)
   t99 = (v4584 * v4528)
  t100 = (v4591 ^ v4309)
  t101 = (v4595 - v4602)
  t102 = (v4618 + v4610)
  t103 = (v4862 - v4672)
  t104 = (v5078 - v4672)
  t105 = (v5114 + v5093)
  t106 = (v5128 ^ v5124)
  t107 = (v5130 * v5124)
  t108 = (v5141 >> 0x3c)
  t109 = (v5150 >> 0x20)
  t110 = (v5152 >> (zext<64>(extract<7:0>(v5143)) & 0x3f))
  t111 = (v5168 ^ v5166)
  t112 = (v5170 * v5166)
  t113 = (v5181 >> 0x3c)
  t114 = (v5190 >> 0x20)
  t115 = (v5192 >> (zext<64>(extract<7:0>(v5183)) & 0x3f))
  t116 = (v5159 ^ v5137)
  t117 = (v5206 * v5124)
  t118 = (v5199 ^ v5177)
  t119 = (v5217 * v5166)
  t120 = (v5224 ^ v5213)
  t121 = (v5235 ^ v5228)
  t122 = (v5248 ^ v5244)
  t123 = (v5250 * v5244)
  t124 = (v5261 >> 0x3c)
  t125 = (v5270 >> 0x20)
  t126 = (v5272 >> (zext<64>(extract<7:0>(v5263)) & 0x3f))
  t127 = (v5279 ^ v5257)
  t128 = (v5286 * v5244)
  t129 = (v5293 ^ v5213)
  t130 = (v5304 ^ v5297)
  t131 = (v5338 - v5330)
  t132 = (v5306 | v5237)
  t133 = concat(0xcbd038, ((v5370 == 1) ? 0x1 : 0x0))
  t134 = (v5376 ^ v5374)
  t135 = (v5380 * v5374)
  t136 = (v5391 >> 0x3c)
  t137 = (v5400 >> 0x20)
  t138 = (v5402 >> (zext<64>(extract<7:0>(v5393)) & 0x3f))
  t139 = (v5409 ^ v5387)
  t140 = (v5438 * v5374)
  t141 = (v5445 ^ v5213)
  t142 = concat(0x0, ((v5471 == 1) ? 0x1 : 0x0))
  t143 = (v5515 ^ v5513)
  t144 = (v5517 * v5513)
  t145 = (v5528 >> 0x3c)
  t146 = (v5537 >> 0x20)
  t147 = (v5539 >> (zext<64>(extract<7:0>(v5530)) & 0x3f))
  t148 = (v5546 ^ v5524)
  t149 = (v5553 * v5513)
  t150 = (v5560 ^ v5213)
  t151 = (v5564 - v4672)
  t152 = (v5603 + v5595)
  t153 = (v5330 + v2792)
  t154 = (v5629 + v5621)
  t155 = (v5662 - v5378)
  t156 = (v5500 - v5378)
  t157 = (v5826 - v5828)
  t158 = (v5842 - v5828)
  t159 = (v5970 - v5968)
  t160 = (v6232 + v2820)
  t161 = (v6248 + v6129)
  t162 = (v6501 * v6503)
  t163 = (v6509 * v6503)
  t164 = (v6515 + v6511)
  t165 = (v6537 + v6529)
  t166 = (v6559 + v6551)
  t167 = (v6581 + v6573)
  t168 = (v6603 + v6595)
  t169 = (v6625 + v6617)
  t170 = (v6505 + v6441)
  t171 = (v6695 + v6687)
  t172 = (v6697 + v5643)
  t173 = (v6861 * v6859)
  t174 = (v6867 >> 0x20)
  t175 = (v6876 >> 0x3c)
  t176 = (v6869 >> (zext<64>(extract<7:0>(v6878)) & 0x3f))
  t177 = (v6885 ^ v6863)
  t178 = (v6892 * v6859)
  t179 = (v6899 ^ v6857)
  t180 = (v6910 * v6903)
  t181 = (v6916 ^ v6912)
  t182 = (v6903 * v6933)
  t183 = (v6939 ^ v6935)
  t184 = extract<63:0>(bvudiv(0x0, zext<?>(v6747)))
  t185 = extract<63:0>(bvurem(0x0, zext<?>(v6747)))
  t186 = extract<63:56>(v2059)
  t187 = extract<55:48>(v2059)
  t188 = extract<47:40>(v2059)
  t189 = extract<39:32>(v2059)
  t190 = extract<31:24>(v2059)
  t191 = extract<23:16>(v2059)
  t192 = extract<15:8>(v2059)
  t193 = extract<63:56>(v2050)
  t194 = extract<55:48>(v2050)
  t195 = extract<47:40>(v2050)
  t196 = extract<39:32>(v2050)
  t197 = extract<31:24>(v2050)
  t198 = extract<23:16>(v2050)
  t199 = extract<15:8>(v2050)
  t200 = extract<63:56>(v2056)
  t201 = extract<55:48>(v2056)
  t202 = extract<47:40>(v2056)
  t203 = extract<39:32>(v2056)
  t204 = extract<31:24>(v2056)
  t205 = extract<23:16>(v2056)
  t206 = extract<15:8>(v2056)
  t207 = extract<63:56>(v2048)
  t208 = extract<55:48>(v2048)
  t209 = extract<47:40>(v2048)
  t210 = extract<39:32>(v2048)
  t211 = extract<31:24>(v2048)
  t212 = extract<23:16>(v2048)
  t213 = extract<15:8>(v2048)
  t214 = extract<63:56>(v2049)
  t215 = extract<55:48>(v2049)
  t216 = extract<47:40>(v2049)
  t217 = extract<39:32>(v2049)
  t218 = extract<31:24>(v2049)
  t219 = extract<23:16>(v2049)
  t220 = extract<15:8>(v2049)
  t221 = extract<63:56>(v2055)
  t222 = extract<55:48>(v2055)
  t223 = extract<47:40>(v2055)
  t224 = extract<39:32>(v2055)
  t225 = extract<31:24>(v2055)
  t226 = extract<23:16>(v2055)
  t227 = extract<15:8>(v2055)
  t228 = extract<63:56>(v2054)
  t229 = extract<55:48>(v2054)
  t230 = extract<47:40>(v2054)
  t231 = extract<39:32>(v2054)
  t232 = extract<31:24>(v2054)
  t233 = extract<23:16>(v2054)
  t234 = extract<15:8>(v2054)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2247)
  t243 = extract<55:48>(v2247)
  t244 = extract<47:40>(v2247)
  t245 = extract<39:32>(v2247)
  t246 = extract<31:24>(v2247)
  t247 = extract<23:16>(v2247)
  t248 = extract<15:8>(v2247)
  t249 = extract<63:56>(v2058)
  t250 = extract<55:48>(v2058)
  t251 = extract<47:40>(v2058)
  t252 = extract<39:32>(v2058)
  t253 = extract<31:24>(v2058)
  t254 = extract<23:16>(v2058)
  t255 = extract<15:8>(v2058)
  t256 = extract<63:56>(v2053)
  t257 = extract<55:48>(v2053)
  t258 = extract<47:40>(v2053)
  t259 = extract<39:32>(v2053)
  t260 = extract<31:24>(v2053)
  t261 = extract<23:16>(v2053)
  t262 = extract<15:8>(v2053)
  t263 = extract<63:56>(v2057)
  t264 = extract<55:48>(v2057)
  t265 = extract<47:40>(v2057)
  t266 = extract<39:32>(v2057)
  t267 = extract<31:24>(v2057)
  t268 = extract<23:16>(v2057)
  t269 = extract<15:8>(v2057)
  t270 = extract<63:56>(v2805)
  t271 = extract<55:48>(v2805)
  t272 = extract<47:40>(v2805)
  t273 = extract<39:32>(v2805)
  t274 = extract<31:24>(v2805)
  t275 = extract<23:16>(v2805)
  t276 = extract<15:8>(v2805)
  t277 = extract<63:56>(v2820)
  t278 = extract<55:48>(v2820)
  t279 = extract<47:40>(v2820)
  t280 = extract<39:32>(v2820)
  t281 = extract<31:24>(v2820)
  t282 = extract<23:16>(v2820)
  t283 = extract<15:8>(v2820)
  t284 = extract<63:56>(v2907)
  t285 = extract<55:48>(v2907)
  t286 = extract<47:40>(v2907)
  t287 = extract<39:32>(v2907)
  t288 = extract<31:24>(v2907)
  t289 = extract<23:16>(v2907)
  t290 = extract<15:8>(v2907)
  t291 = extract<63:56>(v2949)
  t292 = extract<55:48>(v2949)
  t293 = extract<47:40>(v2949)
  t294 = extract<39:32>(v2949)
  t295 = extract<31:24>(v2949)
  t296 = extract<23:16>(v2949)
  t297 = extract<15:8>(v2949)
  t298 = extract<63:56>(v2964)
  t299 = extract<55:48>(v2964)
  t300 = extract<47:40>(v2964)
  t301 = extract<39:32>(v2964)
  t302 = extract<31:24>(v2964)
  t303 = extract<23:16>(v2964)
  t304 = extract<15:8>(v2964)
  t305 = extract<63:56>(v2977)
  t306 = extract<55:48>(v2977)
  t307 = extract<47:40>(v2977)
  t308 = extract<39:32>(v2977)
  t309 = extract<31:24>(v2977)
  t310 = extract<23:16>(v2977)
  t311 = extract<15:8>(v2977)
  t312 = extract<63:56>(v3003)
  t313 = extract<55:48>(v3003)
  t314 = extract<47:40>(v3003)
  t315 = extract<39:32>(v3003)
  t316 = extract<31:24>(v3003)
  t317 = extract<23:16>(v3003)
  t318 = extract<15:8>(v3003)
  t319 = extract<63:56>(v3018)
  t320 = extract<55:48>(v3018)
  t321 = extract<47:40>(v3018)
  t322 = extract<39:32>(v3018)
  t323 = extract<31:24>(v3018)
  t324 = extract<23:16>(v3018)
  t325 = extract<15:8>(v3018)
  t326 = extract<63:56>(v3725)
  t327 = extract<55:48>(v3725)
  t328 = extract<47:40>(v3725)
  t329 = extract<39:32>(v3725)
  t330 = extract<31:24>(v3725)
  t331 = extract<23:16>(v3725)
  t332 = extract<15:8>(v3725)
  t333 = extract<63:56>(v3779)
  t334 = extract<55:48>(v3779)
  t335 = extract<47:40>(v3779)
  t336 = extract<39:32>(v3779)
  t337 = extract<31:24>(v3779)
  t338 = extract<23:16>(v3779)
  t339 = extract<15:8>(v3779)
  t340 = (v4160 - v4167)
  t341 = (extract<31:0>(v4186) & extract<31:0>(v4092))
  t342 = extract<63:56>(v4231)
  t343 = extract<55:48>(v4231)
  t344 = extract<47:40>(v4231)
  t345 = extract<39:32>(v4231)
  t346 = extract<31:24>(v4230)
  t347 = extract<23:16>(v4230)
  t348 = extract<15:8>(v4230)
  t349 = (v5449 - v5456)
  t350 = extract<63:56>(v5643)
  t351 = extract<55:48>(v5643)
  t352 = extract<47:40>(v5643)
  t353 = extract<39:32>(v5643)
  t354 = extract<31:24>(v5643)
  t355 = extract<23:16>(v5643)
  t356 = extract<15:8>(v5643)
  t357 = extract<63:56>(v5778)
  t358 = extract<55:48>(v5778)
  t359 = extract<47:40>(v5778)
  t360 = extract<39:32>(v5778)
  t361 = extract<31:24>(v5778)
  t362 = extract<23:16>(v5778)
  t363 = extract<15:8>(v5778)
  t364 = extract<63:56>(v5852)
  t365 = extract<55:48>(v5852)
  t366 = extract<47:40>(v5852)
  t367 = extract<39:32>(v5852)
  t368 = extract<31:24>(v5852)
  t369 = extract<23:16>(v5852)
  t370 = extract<15:8>(v5852)
  t371 = extract<63:56>(v5893)
  t372 = extract<55:48>(v5893)
  t373 = extract<47:40>(v5893)
  t374 = extract<39:32>(v5893)
  t375 = extract<31:24>(v5893)
  t376 = extract<23:16>(v5893)
  t377 = extract<15:8>(v5893)
  t378 = extract<63:56>(v6299)
  t379 = extract<55:48>(v6299)
  t380 = extract<47:40>(v6299)
  t381 = extract<39:32>(v6299)
  t382 = extract<31:24>(v6299)
  t383 = extract<23:16>(v6299)
  t384 = extract<15:8>(v6299)
  t385 = extract<63:56>(v6312)
  t386 = extract<55:48>(v6312)
  t387 = extract<47:40>(v6312)
  t388 = extract<39:32>(v6312)
  t389 = extract<31:24>(v6312)
  t390 = extract<23:16>(v6312)
  t391 = extract<15:8>(v6312)
  t392 = extract<63:56>(v6053)
  t393 = extract<55:48>(v6053)
  t394 = extract<47:40>(v6053)
  t395 = extract<39:32>(v6053)
  t396 = extract<31:24>(v6053)
  t397 = extract<23:16>(v6053)
  t398 = extract<15:8>(v6053)
  t399 = extract<63:56>(v6260)
  t400 = extract<55:48>(v6260)
  t401 = extract<47:40>(v6260)
  t402 = extract<39:32>(v6260)
  t403 = extract<31:24>(v6260)
  t404 = extract<23:16>(v6260)
  t405 = extract<15:8>(v6260)
  t406 = extract<63:56>(v6783)
  t407 = extract<55:48>(v6783)
  t408 = extract<47:40>(v6783)
  t409 = extract<39:32>(v6783)
  t410 = extract<31:24>(v6783)
  t411 = extract<23:16>(v6783)
  t412 = extract<15:8>(v6783)
  t413 = extract<63:56>(v6741)
  t414 = extract<55:48>(v6741)
  t415 = extract<47:40>(v6741)
  t416 = extract<39:32>(v6741)
  t417 = extract<31:24>(v6741)
  t418 = extract<23:16>(v6741)
  t419 = extract<15:8>(v6741)
  t420 = extract<63:56>(v6775)
  t421 = extract<55:48>(v6775)
  t422 = extract<47:40>(v6775)
  t423 = extract<39:32>(v6775)
  t424 = extract<31:24>(v6775)
  t425 = extract<23:16>(v6775)
  t426 = extract<15:8>(v6775)
  t427 = (v6769 & v6918)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18007430b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b57e8f: mov rbp, rsp
    rbp = v2770;

    // 0x180b57e99: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180b57ea1: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180b57eaa: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x180b57eaf: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x180b57eb7: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180b57ec6: mov rdx, rcx
    rdx = v2824;

    // 0x180b57ec9: sub rdx, rdi
    rdx = t1;

    // 0x180b57f02: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180b57f25: imul rdx, r13
    rdx = v2828;

    // 0x180b57f29: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180b57f35: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180b57f3d: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180b57f49: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x180b57f67: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x180b57f76: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180b57f7e: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x180b57fd6: add r11, rdi
    r11 = v3079;

    // 0x180b57fef: or rdx, r8
    rdx = v3050;

    // 0x180b5800f: mov rdi, rcx
    rdi = v2824;

    // 0x180b58015: imul rdi, r13
    rdi = v3183;

    // 0x180b58037: mov rdx, rcx
    rdx = v2824;

    // 0x180b5803a: sub rdx, rax
    rdx = t2;

    // 0x180b5803d: imul rdx, r13
    rdx = v3227;

    // 0x180b58052: mov rax, rcx
    rax = v2824;

    // 0x180b58058: mov rdx, rax
    rdx = v3261;

    // 0x180b5806b: imul rdi, r13
    rdi = v3281;

    // 0x180b580cd: mov r8, rax
    r8 = v3261;

    // 0x180b580e8: add r12, rdi
    r12 = v3341;

    // 0x180b5811c: sub rdi, r8
    rdi = v3480;

    // 0x180b58136: add r12, r8
    r12 = v3517;

    // 0x180b58139: mov r15, qword ptr [rbp - 0x30]
    r15 = v2864;

    // 0x180b58141: add r12, r9
    r12 = v3525;

    // 0x180b58151: mov r8, rsi
    r8 = v3016;

    // 0x180b581aa: sub rax, rdi
    rax = v3648;

    // 0x180b581bd: add r9, rdi
    r9 = v3674;

    // 0x180b581c4: add r9, r8
    r9 = v3682;

    // 0x180b581ce: mov r8, qword ptr [rbp - 0x10]
    r8 = v3018;

    // 0x180b581d2: sub rcx, r8
    rcx = t3;

    // 0x180b581d5: mov rax, r13
    rax = v2943;

    // 0x180b581d8: imul rax, rcx
    rax = v3715;

    // 0x180b581f0: sub rcx, rdi
    rcx = t4;

    // 0x180b581fd: add rax, rcx
    rax = t5;

    // 0x180b58200: imul rax, r13
    rax = v3759;

    // 0x180b58204: add rdi, r8
    rdi = t6;

    // 0x180b58207: add rdi, rax
    rdi = t7;

    // 0x180b5821b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2964;

    // 0x180b5821f: mov r9, rdi
    r9 = v3800;

    // 0x180b58222: xor r9, rax
    r9 = t8;

    // 0x180b58225: imul r9, rax
    r9 = t9;

    // 0x180b58229: mov rcx, r9
    rcx = v3811;

    // 0x180b5822c: shr rcx, 0x3c
    rcx = t10;

    // 0x180b58230: mov r8, r9
    r8 = v3811;

    // 0x180b58233: shr r8, 0x20
    r8 = t11;

    // 0x180b58237: shr r8, cl
    r8 = t12;

    // 0x180b58244: mov r15, rdi
    r15 = v3800;

    // 0x180b58247: mov r11, rdi
    r11 = v3800;

    // 0x180b5824a: xor r15, r14
    r15 = t13;

    // 0x180b5824d: imul r15, r14
    r15 = t14;

    // 0x180b58251: mov rcx, r15
    rcx = v3853;

    // 0x180b58254: shr rcx, 0x3c
    rcx = t15;

    // 0x180b58258: mov rdi, r15
    rdi = v3853;

    // 0x180b5825b: shr rdi, 0x20
    rdi = t16;

    // 0x180b5825f: shr rdi, cl
    rdi = t17;

    // 0x180b58262: xor r8, r9
    r8 = t18;

    // 0x180b58265: imul r8, rax
    r8 = t19;

    // 0x180b58269: xor rdi, r15
    rdi = t20;

    // 0x180b5826c: imul rdi, r14
    rdi = t21;

    // 0x180b58270: xor r8, rdi
    r8 = t22;

    // 0x180b5827d: add rdx, r8
    rdx = t23;

    // 0x180b5828a: mov r9, r11
    r9 = v3844;

    // 0x180b5828d: xor r9, r8
    r9 = t24;

    // 0x180b58290: imul r9, r8
    r9 = t25;

    // 0x180b58294: mov rcx, r9
    rcx = v3932;

    // 0x180b58297: shr rcx, 0x3c
    rcx = t26;

    // 0x180b5829b: mov r14, r9
    r14 = v3932;

    // 0x180b5829e: shr r14, 0x20
    r14 = t27;

    // 0x180b582a2: shr r14, cl
    r14 = t28;

    // 0x180b582a5: xor r14, r9
    r14 = t29;

    // 0x180b582a8: imul r14, r8
    r14 = t30;

    // 0x180b582ac: xor r14, rdi
    r14 = t31;

    // 0x180b582b9: xor r9, r14
    r9 = t32;

    // 0x180b582c6: mov r14, r11
    r14 = v3844;

    // 0x180b582c9: xor r14, r8
    r14 = t33;

    // 0x180b582cc: imul r14, r8
    r14 = t34;

    // 0x180b582d0: mov rcx, r14
    rcx = v3999;

    // 0x180b582d3: shr rcx, 0x3c
    rcx = t35;

    // 0x180b582d7: mov r15, r14
    r15 = v3999;

    // 0x180b582da: shr r15, 0x20
    r15 = t36;

    // 0x180b582de: shr r15, cl
    r15 = t37;

    // 0x180b582e1: xor r15, r14
    r15 = t38;

    // 0x180b582e4: imul r15, r8
    r15 = t39;

    // 0x180b582e8: xor r15, rdi
    r15 = t40;

    // 0x180b582f5: xor rcx, r15
    rcx = t41;

    // 0x180b582f8: imul r13, qword ptr [rbp - 0x78]
    r13 = v3568;

    // 0x180b5830b: or rcx, r9
    rcx = t42;

    // 0x180b5830e: sete r8b
    r8 = t43;

    // 0x180b5831c: mov r14, r11
    r14 = v3844;

    // 0x180b5831f: xor r14, r9
    r14 = t44;

    // 0x180b58322: imul r14, r9
    r14 = t45;

    // 0x180b58326: mov rcx, r14
    rcx = v4105;

    // 0x180b58329: shr rcx, 0x3c
    rcx = t46;

    // 0x180b5832d: mov r15, r14
    r15 = v4105;

    // 0x180b58330: shr r15, 0x20
    r15 = t47;

    // 0x180b58334: shr r15, cl
    r15 = t48;

    // 0x180b58341: mov r13, qword ptr [rbp - 0x68]
    r13 = v3320;

    // 0x180b58349: xor r15, r14
    r15 = t49;

    // 0x180b5834c: imul r15, r9
    r15 = t50;

    // 0x180b58350: xor r15, rdi
    r15 = t51;

    // 0x180b58362: sete dil
    rdi = t52;

    // 0x180b58366: mov r15, rdi
    r15 = v4184;

    // 0x180b58373: mov rax, qword ptr [rbp - 0x38]
    rax = v2907;

    // 0x180b58377: mov rbx, rax
    rbx = v4190;

    // 0x180b5837a: xor rbx, rdi
    rbx = t53;

    // 0x180b5837d: imul rbx, rdi
    rbx = t54;

    // 0x180b58381: mov rcx, rbx
    rcx = v4201;

    // 0x180b58384: shr rcx, 0x3c
    rcx = t55;

    // 0x180b58388: mov r9, rbx
    r9 = v4201;

    // 0x180b5838b: shr r9, 0x20
    r9 = t56;

    // 0x180b5838f: shr r9, cl
    r9 = t57;

    // 0x180b58392: and r15d, r8d
    r15 = t58;

    // 0x180b58395: mov r13, r15
    r13 = v4231;

    // 0x180b5839f: xor r9, rbx
    r9 = t59;

    // 0x180b583a2: imul r9, rdi
    r9 = t60;

    // 0x180b583b0: mov rbx, rax
    rbx = v4190;

    // 0x180b583b3: xor rbx, r8
    rbx = t61;

    // 0x180b583b6: imul rbx, r8
    rbx = t62;

    // 0x180b583ba: mov rcx, rbx
    rcx = v4273;

    // 0x180b583bd: shr rcx, 0x3c
    rcx = t63;

    // 0x180b583c1: mov rdi, rbx
    rdi = v4273;

    // 0x180b583c4: shr rdi, 0x20
    rdi = t64;

    // 0x180b583c8: shr rdi, cl
    rdi = t65;

    // 0x180b583cb: xor rdi, rbx
    rdi = t66;

    // 0x180b583ce: imul rdi, r8
    rdi = t67;

    // 0x180b583d2: xor r9, rdi
    r9 = t68;

    // 0x180b583df: xor r8, r9
    r8 = t69;

    // 0x180b583ec: mov r14, rax
    r14 = v4190;

    // 0x180b583ef: xor r14, rbx
    r14 = t70;

    // 0x180b583f2: imul r14, rbx
    r14 = t71;

    // 0x180b583f6: mov rcx, r14
    rcx = v4340;

    // 0x180b583f9: shr rcx, 0x3c
    rcx = t72;

    // 0x180b583fd: mov r9, r14
    r9 = v4340;

    // 0x180b58400: shr r9, 0x20
    r9 = t73;

    // 0x180b58404: shr r9, cl
    r9 = t74;

    // 0x180b58407: xor r9, r14
    r9 = t75;

    // 0x180b5840a: imul r9, rbx
    r9 = t76;

    // 0x180b5840e: xor r9, rdi
    r9 = t77;

    // 0x180b5841b: mov r14, rax
    r14 = v4190;

    // 0x180b5841e: xor r14, rbx
    r14 = t78;

    // 0x180b58421: imul r14, rbx
    r14 = t79;

    // 0x180b58425: mov rcx, r14
    rcx = v4398;

    // 0x180b58428: shr rcx, 0x3c
    rcx = t80;

    // 0x180b5842c: mov r15, r14
    r15 = v4398;

    // 0x180b5842f: shr r15, 0x20
    r15 = t81;

    // 0x180b58433: shr r15, cl
    r15 = t82;

    // 0x180b58440: xor rcx, r9
    rcx = t83;

    // 0x180b58443: or rcx, r8
    rcx = t84;

    // 0x180b58446: xor r15, r14
    r15 = t85;

    // 0x180b58449: imul r15, rbx
    r15 = t86;

    // 0x180b5844d: xor r15, rdi
    r15 = t87;

    // 0x180b5845a: xor r9, r15
    r9 = t88;

    // 0x180b5845d: imul rdx, r13
    rdx = t89;

    // 0x180b58464: mov r13, qword ptr [rbp - 0x28]
    r13 = v3395;

    // 0x180b58479: sub r8, rdx
    r8 = t90;

    // 0x180b58482: or r9, rcx
    r9 = t91;

    // 0x180b58485: sete bl
    rbx = t92;

    // 0x180b58488: mov r15, rbx
    r15 = v4524;

    // 0x180b58495: xor rax, r9
    rax = t93;

    // 0x180b58498: imul rax, r9
    rax = t94;

    // 0x180b5849c: mov rcx, rax
    rcx = v4537;

    // 0x180b5849f: shr rcx, 0x3c
    rcx = t95;

    // 0x180b584a3: mov r14, rax
    r14 = v4537;

    // 0x180b584a6: shr r14, 0x20
    r14 = t96;

    // 0x180b584aa: shr r14, cl
    r14 = t97;

    // 0x180b584b4: xor r14, rax
    r14 = t98;

    // 0x180b584b7: imul r14, r9
    r14 = t99;

    // 0x180b584bb: xor r14, rdi
    r14 = t100;

    // 0x180b584be: add r8, rdx
    r8 = v4470;

    // 0x180b584c1: sub r14, r8
    r14 = t101;

    // 0x180b584ce: add r13, r14
    r13 = t102;

    // 0x180b584db: mov rdi, rsi
    rdi = v3016;

    // 0x180b584de: xor rdi, rax
    rdi = v4628;

    // 0x180b584e5: mov rcx, rdi
    rcx = v4639;

    // 0x180b584ec: mov rdx, rdi
    rdx = v4639;

    // 0x180b584fa: add r13, r8
    r13 = v4602;

    // 0x180b5850e: mov r8, rsi
    r8 = v3016;

    // 0x180b58511: xor r8, rdi
    r8 = v4691;

    // 0x180b58518: mov rcx, r8
    rcx = v4702;

    // 0x180b5851f: mov rax, r8
    rax = v4702;

    // 0x180b5853d: mov r8, rsi
    r8 = v3016;

    // 0x180b58540: xor r8, rdi
    r8 = v4749;

    // 0x180b58547: mov rcx, r8
    rcx = v4760;

    // 0x180b5854e: mov rbx, r8
    rbx = v4760;

    // 0x180b5857c: mov r11, r10
    r11 = v2822;

    // 0x180b58592: mov r9, qword ptr [rbp - 0x20]
    r9 = v2894;

    // 0x180b585a3: sub r8, r13
    r8 = t103;

    // 0x180b585b1: mov r10, r8
    r10 = v4885;

    // 0x180b585cb: mov r8, rsi
    r8 = v3016;

    // 0x180b585ce: xor r8, rdi
    r8 = v4911;

    // 0x180b585d5: mov rcx, r8
    rcx = v4922;

    // 0x180b585dc: mov rbx, r8
    rbx = v4922;

    // 0x180b5860c: mov r8, rcx
    r8 = v5003;

    // 0x180b58619: xor rsi, rdi
    rsi = v5007;

    // 0x180b58620: mov rcx, rsi
    rcx = v5016;

    // 0x180b58627: mov rbx, rsi
    rbx = v5016;

    // 0x180b58637: mov r9, r8
    r9 = v5047;

    // 0x180b58648: sub rbx, r13
    rbx = t104;

    // 0x180b5864b: sub rbx, r10
    rbx = v5085;

    // 0x180b5864e: mov r14, r10
    r14 = v4889;

    // 0x180b58662: add r10, rbx
    r10 = t105;

    // 0x180b5866f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2964;

    // 0x180b58673: mov rsi, rdx
    rsi = v5126;

    // 0x180b58676: xor rsi, rax
    rsi = t106;

    // 0x180b58679: imul rsi, rax
    rsi = t107;

    // 0x180b5867d: mov rcx, rsi
    rcx = v5137;

    // 0x180b58680: shr rcx, 0x3c
    rcx = t108;

    // 0x180b58684: mov r8, rsi
    r8 = v5137;

    // 0x180b58687: shr r8, 0x20
    r8 = t109;

    // 0x180b5868b: shr r8, cl
    r8 = t110;

    // 0x180b58698: mov rbx, rdx
    rbx = v5126;

    // 0x180b5869b: xor rbx, rdi
    rbx = t111;

    // 0x180b5869e: imul rbx, rdi
    rbx = t112;

    // 0x180b586a2: mov rcx, rbx
    rcx = v5177;

    // 0x180b586a5: shr rcx, 0x3c
    rcx = t113;

    // 0x180b586a9: mov r15, rbx
    r15 = v5177;

    // 0x180b586ac: shr r15, 0x20
    r15 = t114;

    // 0x180b586b0: shr r15, cl
    r15 = t115;

    // 0x180b586b3: xor r8, rsi
    r8 = t116;

    // 0x180b586b6: imul r8, rax
    r8 = t117;

    // 0x180b586ba: xor r15, rbx
    r15 = t118;

    // 0x180b586bd: imul r15, rdi
    r15 = t119;

    // 0x180b586c1: xor r15, r8
    r15 = t120;

    // 0x180b586ce: xor rax, r15
    rax = t121;

    // 0x180b586db: mov r15, rdx
    r15 = v5126;

    // 0x180b586de: mov rdi, rdx
    rdi = v5126;

    // 0x180b586e1: xor rdi, rsi
    rdi = t122;

    // 0x180b586e4: imul rdi, rsi
    rdi = t123;

    // 0x180b586e8: mov rcx, rdi
    rcx = v5257;

    // 0x180b586eb: shr rcx, 0x3c
    rcx = t124;

    // 0x180b586ef: mov rbx, rdi
    rbx = v5257;

    // 0x180b586f2: shr rbx, 0x20
    rbx = t125;

    // 0x180b586f6: shr rbx, cl
    rbx = t126;

    // 0x180b586f9: xor rbx, rdi
    rbx = t127;

    // 0x180b586fc: imul rbx, rsi
    rbx = t128;

    // 0x180b58700: xor rbx, r8
    rbx = t129;

    // 0x180b5870d: xor rcx, rbx
    rcx = t130;

    // 0x180b58717: mov r9, qword ptr [rbp - 0x30]
    r9 = v2864;

    // 0x180b58722: add rsi, r13
    rsi = v4672;

    // 0x180b5872f: sub rdi, rsi
    rdi = t131;

    // 0x180b5873d: or rcx, rax
    rcx = t132;

    // 0x180b58740: sete bl
    rbx = t133;

    // 0x180b5874d: mov rax, r15
    rax = v5246;

    // 0x180b58750: mov r14, r15
    r14 = v5246;

    // 0x180b58753: xor rax, rdx
    rax = t134;

    // 0x180b58756: imul rax, rdx
    rax = t135;

    // 0x180b5875a: mov rcx, rax
    rcx = v5387;

    // 0x180b5875d: shr rcx, 0x3c
    rcx = t136;

    // 0x180b58761: mov r15, rax
    r15 = v5387;

    // 0x180b58764: shr r15, 0x20
    r15 = t137;

    // 0x180b58768: shr r15, cl
    r15 = t138;

    // 0x180b58775: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4059;

    // 0x180b58783: xor r15, rax
    r15 = t139;

    // 0x180b58786: imul r15, rdx
    r15 = t140;

    // 0x180b5878a: xor r15, r8
    r15 = t141;

    // 0x180b587a7: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3694;

    // 0x180b587b5: mov rax, qword ptr [rbp - 0xc0]
    rax = v3725;

    // 0x180b587bc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3018;

    // 0x180b587c0: mov r15, qword ptr [rax + rcx]
    r15 = v4136;

    // 0x180b587ce: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3779;

    // 0x180b587d5: mov rdx, qword ptr [rax + rcx]
    rdx = v4136;

    // 0x180b587d9: sete r12b
    r12 = t142;

    // 0x180b587ed: mov rax, r14
    rax = v5378;

    // 0x180b587f0: xor rax, r9
    rax = t143;

    // 0x180b587f3: imul rax, r9
    rax = t144;

    // 0x180b587f7: mov rcx, rax
    rcx = v5524;

    // 0x180b587fa: shr rcx, 0x3c
    rcx = t145;

    // 0x180b587fe: mov rbx, rax
    rbx = v5524;

    // 0x180b58801: shr rbx, 0x20
    rbx = t146;

    // 0x180b58805: shr rbx, cl
    rbx = t147;

    // 0x180b58808: xor rbx, rax
    rbx = t148;

    // 0x180b5880b: imul rbx, r9
    rbx = t149;

    // 0x180b5880f: xor rbx, r8
    rbx = t150;

    // 0x180b58812: sub rbx, r13
    rbx = t151;

    // 0x180b58815: sub rbx, qword ptr [rbp - 0x88]
    rbx = v5571;

    // 0x180b5881c: sub rbx, r10
    rbx = v5579;

    // 0x180b5881f: sub rbx, rdi
    rbx = v5587;

    // 0x180b5882c: add rax, rbx
    rax = t152;

    // 0x180b5882f: add rsi, qword ptr [rbp - 0x80]
    rsi = t153;

    // 0x180b58833: add rsi, rdi
    rsi = v5613;

    // 0x180b58840: add rcx, rsi
    rcx = t154;

    // 0x180b58847: add rcx, rax
    rcx = v5631;

    // 0x180b5884e: mov r13, qword ptr [rbp - 0x40]
    r13 = v2805;

    // 0x180b58852: sub r13, r14
    r13 = t155;

    // 0x180b58855: mov r10, qword ptr [rbp - 0x58]
    r10 = v4566;

    // 0x180b58859: mov rbx, r10
    rbx = v5672;

    // 0x180b5885c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4478;

    // 0x180b58860: or rbx, rsi
    rbx = v5676;

    // 0x180b58863: mov rax, rbx
    rax = v5678;

    // 0x180b5886a: mov r9, qword ptr [rbp - 0x20]
    r9 = v5047;

    // 0x180b5886e: or r9, qword ptr [rbp - 0x28]
    r9 = v4872;

    // 0x180b58872: sub rdx, r14
    rdx = t156;

    // 0x180b58875: sub rdx, rax
    rdx = v5700;

    // 0x180b5887c: add rdx, rax
    rdx = v5687;

    // 0x180b5887f: add r14, rdx
    r14 = v5378;

    // 0x180b58882: mov rax, r13
    rax = v5664;

    // 0x180b58885: sub rax, rdx
    rax = v5736;

    // 0x180b58890: add r14, rdx
    r14 = v5728;

    // 0x180b58893: sub rax, rdx
    rax = v5738;

    // 0x180b5889a: add rax, r14
    rax = v5758;

    // 0x180b588ac: or rdi, qword ptr [rbp - 0xd8]
    rdi = v3365;

    // 0x180b588b3: mov r14, qword ptr [rbp - 0x48]
    r14 = v2949;

    // 0x180b588b7: mov rax, r14
    rax = v5824;

    // 0x180b588ba: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3003;

    // 0x180b588c1: sub rax, r11
    rax = t157;

    // 0x180b588c8: mov r8, qword ptr [rbp - 0x38]
    r8 = v2907;

    // 0x180b588cc: sub r8, r11
    r8 = t158;

    // 0x180b588cf: sub r8, rax
    r8 = v5844;

    // 0x180b588da: add rax, r8
    rax = v5871;

    // 0x180b588dd: add r11, rax
    r11 = v5828;

    // 0x180b588e0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5477;

    // 0x180b588e4: sub r14, rdx
    r14 = v5824;

    // 0x180b588ef: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3320;

    // 0x180b588f3: sub rsi, rdx
    rsi = v5916;

    // 0x180b588f6: sub rsi, r14
    rsi = v5918;

    // 0x180b588fd: mov r13, qword ptr [rbp - 0x50]
    r13 = v5348;

    // 0x180b58901: or rdi, r13
    rdi = v5817;

    // 0x180b58904: or rdi, r12
    rdi = v5940;

    // 0x180b58907: or rdi, r10
    rdi = v5947;

    // 0x180b5890a: or rdi, r9
    rdi = v5954;

    // 0x180b5890d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2990;

    // 0x180b58914: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2977;

    // 0x180b5891b: sub r10, rcx
    r10 = t159;

    // 0x180b58922: add rcx, rbx
    rcx = v5968;

    // 0x180b5892c: or r9, r13
    r9 = v5938;

    // 0x180b58936: mov r9, qword ptr [rbp - 0x38]
    r9 = v5852;

    // 0x180b5893a: sub r9, r8
    r9 = v6023;

    // 0x180b5893d: add r11, rax
    r11 = v5883;

    // 0x180b58940: sub r9, rax
    r9 = v6025;

    // 0x180b58947: add r9, r11
    r9 = v6033;

    // 0x180b5894a: add rsi, r14
    rsi = v5912;

    // 0x180b5894d: add rdx, rsi
    rdx = v6061;

    // 0x180b58950: mov r14, qword ptr [rbp - 0x48]
    r14 = v5893;

    // 0x180b58954: sub r14, rsi
    r14 = v6077;

    // 0x180b5895e: add rdx, rsi
    rdx = v6095;

    // 0x180b58961: sub r14, rsi
    r14 = v6079;

    // 0x180b58968: add r14, rdx
    r14 = v6099;

    // 0x180b58986: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2822;

    // 0x180b58993: sub rdx, r15
    rdx = v6148;

    // 0x180b589a3: add rcx, r15
    rcx = v5984;

    // 0x180b589a6: add r15, rbx
    r15 = v5980;

    // 0x180b589a9: sub r10, r15
    r10 = v5972;

    // 0x180b589b0: add rcx, r8
    rcx = v6174;

    // 0x180b589b3: sub r10, r8
    r10 = v6190;

    // 0x180b589ba: add r10, rcx
    r10 = v6202;

    // 0x180b589bd: mov rdx, r10
    rdx = v6222;

    // 0x180b589c0: mov r11, qword ptr [rbp - 0x108]
    r11 = v3079;

    // 0x180b589c7: add r11, qword ptr [rbp - 0x118]
    r11 = t160;

    // 0x180b589ce: mov r8, qword ptr [rbp - 0x110]
    r8 = v3098;

    // 0x180b589d5: imul r8, rdi
    r8 = v6242;

    // 0x180b589d9: imul r11, rdi
    r11 = v6234;

    // 0x180b589e0: add r11, rax
    r11 = t161;

    // 0x180b589e3: mov rax, r12
    rax = v5506;

    // 0x180b589e6: or rax, r13
    rax = v5938;

    // 0x180b589ec: mov r10, qword ptr [rbp - 0x18]
    r10 = v5797;

    // 0x180b589f3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4985;

    // 0x180b58a01: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2673;

    // 0x180b58a08: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5643;

    // 0x180b58a0f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5778;

    // 0x180b58a37: mov r14, rcx
    r14 = v6297;

    // 0x180b58a45: or rdx, rax
    rdx = v6398;

    // 0x180b58a48: imul rdx, qword ptr [rbp - 0x78]
    rdx = v3568;

    // 0x180b58a6f: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2818;

    // 0x180b58a83: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2792;

    // 0x180b58aa8: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4231;

    // 0x180b58aaf: imul rax, rcx
    rax = t162;

    // 0x180b58abd: imul rsi, rcx
    rsi = t163;

    // 0x180b58acb: add rdx, rsi
    rdx = t164;

    // 0x180b58ad3: sub rsi, rdx
    rsi = v6511;

    // 0x180b58ae0: add rdi, rsi
    rdi = t165;

    // 0x180b58ae8: sub rsi, rdi
    rsi = v6529;

    // 0x180b58af5: add r8, rsi
    r8 = t166;

    // 0x180b58afd: sub rsi, r8
    rsi = v6551;

    // 0x180b58b0a: add r9, rsi
    r9 = t167;

    // 0x180b58b12: sub rsi, r9
    rsi = v6573;

    // 0x180b58b1f: add r10, rsi
    r10 = t168;

    // 0x180b58b26: sub rsi, r10
    rsi = v6595;

    // 0x180b58b33: add r11, rsi
    r11 = t169;

    // 0x180b58b3a: add rax, rbx
    rax = t170;

    // 0x180b58b3d: add rax, rdx
    rax = v6639;

    // 0x180b58b40: add rax, rdi
    rax = v6647;

    // 0x180b58b43: add rax, r8
    rax = v6655;

    // 0x180b58b46: add rax, r9
    rax = v6663;

    // 0x180b58b49: add rax, r10
    rax = v6671;

    // 0x180b58b4c: add rax, r11
    rax = v6679;

    // 0x180b58b59: add rdx, rax
    rdx = t171;

    // 0x180b58b5c: add rdx, qword ptr [rbp - 0x10]
    rdx = t172;

    // 0x180b58b60: mov r12, r14
    r12 = v6380;

    // 0x180b58b6a: pop rbp
    rbp = v2057;

    // 0x1803d05ca: mov rsp, r12
    rsp = v6713;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6312;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6053;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6119;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6252;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6230;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6260;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6757;

    // 0x18014a178: mov rax, rcx
    rax = v6755;

    // 0x18014a185: mov rsi, rcx
    rsi = v6755;

    // 0x18014a188: imul rsi, r11
    rsi = t173;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6863;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t174;

    // 0x18014a193: mov rcx, rsi
    rcx = v6863;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t175;

    // 0x18014a19a: shr rdx, cl
    rdx = t176;

    // 0x18014a19d: xor rdx, rsi
    rdx = t177;

    // 0x18014a1a0: imul rdx, r11
    rdx = t178;

    // 0x18014a1a4: xor rdx, rax
    rdx = t179;

    // 0x18014a1b1: imul rax, rdx
    rax = t180;

    // 0x18014a1bf: xor rcx, rax
    rcx = t181;

    // 0x18014a1d1: imul rdx, rax
    rdx = t182;

    // 0x18014a1df: xor rsi, rdx
    rsi = t183;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6918;

    // 0x18014a1ea: mov rax, r11
    rax = v6948;

    // 0x18014a1f0: div r8
    rax = t184;
    rdx = t185;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t186;
    *(uint8_t*)0x7fff001fee4e = t187;
    *(uint8_t*)0x7fff001fee4d = t188;
    *(uint8_t*)0x7fff001fee4c = t189;
    *(uint8_t*)0x7fff001fee4b = t190;
    *(uint8_t*)0x7fff001fee4a = t191;
    *(uint8_t*)0x7fff001fee49 = t192;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t193;
    *(uint8_t*)0x7fff001fee7e = t194;
    *(uint8_t*)0x7fff001fee7d = t195;
    *(uint8_t*)0x7fff001fee7c = t196;
    *(uint8_t*)0x7fff001fee7b = t197;
    *(uint8_t*)0x7fff001fee7a = t198;
    *(uint8_t*)0x7fff001fee79 = t199;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t200;
    *(uint8_t*)0x7fff001fee26 = t201;
    *(uint8_t*)0x7fff001fee25 = t202;
    *(uint8_t*)0x7fff001fee24 = t203;
    *(uint8_t*)0x7fff001fee23 = t204;
    *(uint8_t*)0x7fff001fee22 = t205;
    *(uint8_t*)0x7fff001fee21 = t206;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t207;
    *(uint8_t*)0x7fff001feebe = t208;
    *(uint8_t*)0x7fff001feebd = t209;
    *(uint8_t*)0x7fff001feebc = t210;
    *(uint8_t*)0x7fff001feebb = t211;
    *(uint8_t*)0x7fff001feeba = t212;
    *(uint8_t*)0x7fff001feeb9 = t213;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t214;
    *(uint8_t*)0x7fff001feec6 = t215;
    *(uint8_t*)0x7fff001feec5 = t216;
    *(uint8_t*)0x7fff001feec4 = t217;
    *(uint8_t*)0x7fff001feec3 = t218;
    *(uint8_t*)0x7fff001feec2 = t219;
    *(uint8_t*)0x7fff001feec1 = t220;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t221;
    *(uint8_t*)0x7fff001feee6 = t222;
    *(uint8_t*)0x7fff001feee5 = t223;
    *(uint8_t*)0x7fff001feee4 = t224;
    *(uint8_t*)0x7fff001feee3 = t225;
    *(uint8_t*)0x7fff001feee2 = t226;
    *(uint8_t*)0x7fff001feee1 = t227;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t228;
    *(uint8_t*)0x7fff001feefe = t229;
    *(uint8_t*)0x7fff001feefd = t230;
    *(uint8_t*)0x7fff001feefc = t231;
    *(uint8_t*)0x7fff001feefb = t232;
    *(uint8_t*)0x7fff001feefa = t233;
    *(uint8_t*)0x7fff001feef9 = t234;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t235;
    *(uint8_t*)0x7fff001fef0e = t236;
    *(uint8_t*)0x7fff001fef0d = t237;
    *(uint8_t*)0x7fff001fef0c = t238;
    *(uint8_t*)0x7fff001fef0b = t239;
    *(uint8_t*)0x7fff001fef0a = t240;
    *(uint8_t*)0x7fff001fef09 = t241;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t242;
    *(uint8_t*)0x7fff001fef36 = t243;
    *(uint8_t*)0x7fff001fef35 = t244;
    *(uint8_t*)0x7fff001fef34 = t245;
    *(uint8_t*)0x7fff001fef33 = t246;
    *(uint8_t*)0x7fff001fef32 = t247;
    *(uint8_t*)0x7fff001fef31 = t248;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t249;
    *(uint8_t*)0x7fff001fef66 = t250;
    *(uint8_t*)0x7fff001fef65 = t251;
    *(uint8_t*)0x7fff001fef64 = t252;
    *(uint8_t*)0x7fff001fef63 = t253;
    *(uint8_t*)0x7fff001fef62 = t254;
    *(uint8_t*)0x7fff001fef61 = t255;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t256;
    *(uint8_t*)0x7fff001fef7e = t257;
    *(uint8_t*)0x7fff001fef7d = t258;
    *(uint8_t*)0x7fff001fef7c = t259;
    *(uint8_t*)0x7fff001fef7b = t260;
    *(uint8_t*)0x7fff001fef7a = t261;
    *(uint8_t*)0x7fff001fef79 = t262;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t263;
    *(uint8_t*)0x7fff001fefbe = t264;
    *(uint8_t*)0x7fff001fefbd = t265;
    *(uint8_t*)0x7fff001fefbc = t266;
    *(uint8_t*)0x7fff001fefbb = t267;
    *(uint8_t*)0x7fff001fefba = t268;
    *(uint8_t*)0x7fff001fefb9 = t269;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803b8611: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18007431c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18007432d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b57e8e: push rbp
    *(uint8_t*)0x7fff001fee37 = t263;
    *(uint8_t*)0x7fff001fee36 = t264;
    *(uint8_t*)0x7fff001fee35 = t265;
    *(uint8_t*)0x7fff001fee34 = t266;
    *(uint8_t*)0x7fff001fee33 = t267;
    *(uint8_t*)0x7fff001fee32 = t268;
    *(uint8_t*)0x7fff001fee31 = t269;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b57e9d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x71;
    *(uint8_t*)0x7fff001fedb6 = 0xbc;
    *(uint8_t*)0x7fff001fedb5 = 0x9a;
    *(uint8_t*)0x7fff001fedb4 = 0xe1;
    *(uint8_t*)0x7fff001fedb3 = 0x1;
    *(uint8_t*)0x7fff001fedb2 = 0x3c;
    *(uint8_t*)0x7fff001fedb1 = 0xd;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x180b57ea6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t270;
    *(uint8_t*)0x7fff001fedf6 = t271;
    *(uint8_t*)0x7fff001fedf5 = t272;
    *(uint8_t*)0x7fff001fedf4 = t273;
    *(uint8_t*)0x7fff001fedf3 = t274;
    *(uint8_t*)0x7fff001fedf2 = t275;
    *(uint8_t*)0x7fff001fedf1 = t276;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x180b57ecc: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t277;
    *(uint8_t*)0x7fff001fed1e = t278;
    *(uint8_t*)0x7fff001fed1d = t279;
    *(uint8_t*)0x7fff001fed1c = t280;
    *(uint8_t*)0x7fff001fed1b = t281;
    *(uint8_t*)0x7fff001fed1a = t282;
    *(uint8_t*)0x7fff001fed19 = t283;
    *(uint64_t*)0x7fff001fed18 = v2820;

    // 0x180b57edf: cmp r10, rax
    *(bytes<0>*)<sym> = 0x88573743f5d6e1ca;

    // 0x180b57ee6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2864;

    // 0x180b57ef7: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa6270d8de627c7b4;

    // 0x180b57efe: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2894;

    // 0x180b57f07: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t284;
    *(uint8_t*)0x7fff001fedfe = t285;
    *(uint8_t*)0x7fff001fedfd = t286;
    *(uint8_t*)0x7fff001fedfc = t287;
    *(uint8_t*)0x7fff001fedfb = t288;
    *(uint8_t*)0x7fff001fedfa = t289;
    *(uint8_t*)0x7fff001fedf9 = t290;
    *(uint64_t*)0x7fff001fedf8 = v2907;

    // 0x180b57f15: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa6270d8de627c7b3;

    // 0x180b57f1b: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180b57f31: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t291;
    *(uint8_t*)0x7fff001fedee = t292;
    *(uint8_t*)0x7fff001feded = t293;
    *(uint8_t*)0x7fff001fedec = t294;
    *(uint8_t*)0x7fff001fedeb = t295;
    *(uint8_t*)0x7fff001fedea = t296;
    *(uint8_t*)0x7fff001fede9 = t297;
    *(uint64_t*)0x7fff001fede8 = v2949;

    // 0x180b57f45: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t298;
    *(uint8_t*)0x7fff001fee1e = t299;
    *(uint8_t*)0x7fff001fee1d = t300;
    *(uint8_t*)0x7fff001fee1c = t301;
    *(uint8_t*)0x7fff001fee1b = t302;
    *(uint8_t*)0x7fff001fee1a = t303;
    *(uint8_t*)0x7fff001fee19 = t304;
    *(uint64_t*)0x7fff001fee18 = v2964;

    // 0x180b57f51: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t305;
    *(uint8_t*)0x7fff001fed3e = t306;
    *(uint8_t*)0x7fff001fed3d = t307;
    *(uint8_t*)0x7fff001fed3c = t308;
    *(uint8_t*)0x7fff001fed3b = t309;
    *(uint8_t*)0x7fff001fed3a = t310;
    *(uint8_t*)0x7fff001fed39 = t311;
    *(uint64_t*)0x7fff001fed38 = v2977;

    // 0x180b57f60: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v2990;

    // 0x180b57f6f: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t312;
    *(uint8_t*)0x7fff001fed4e = t313;
    *(uint8_t*)0x7fff001fed4d = t314;
    *(uint8_t*)0x7fff001fed4c = t315;
    *(uint8_t*)0x7fff001fed4b = t316;
    *(uint8_t*)0x7fff001fed4a = t317;
    *(uint8_t*)0x7fff001fed49 = t318;
    *(uint64_t*)0x7fff001fed48 = v3003;

    // 0x180b57f86: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t319;
    *(uint8_t*)0x7fff001fee26 = t320;
    *(uint8_t*)0x7fff001fee25 = t321;
    *(uint8_t*)0x7fff001fee24 = t322;
    *(uint8_t*)0x7fff001fee23 = t323;
    *(uint8_t*)0x7fff001fee22 = t324;
    *(uint8_t*)0x7fff001fee21 = t325;
    *(uint64_t*)0x7fff001fee20 = v3018;

    // 0x180b57f8a: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x180b57fbb: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x10;
    *(uint8_t*)0x7fff001fed36 = 0xdd;
    *(uint8_t*)0x7fff001fed35 = 0x84;
    *(uint8_t*)0x7fff001fed34 = 0x6e;
    *(uint8_t*)0x7fff001fed33 = 0x34;
    *(uint8_t*)0x7fff001fed32 = 0xae;
    *(uint8_t*)0x7fff001fed31 = 0x8d;
    *(uint64_t*)0x7fff001fed30 = v3059;

    // 0x180b57fcf: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xb6;
    *(uint8_t*)0x7fff001fed2e = 0xea;
    *(uint8_t*)0x7fff001fed2d = 0x1;
    *(uint8_t*)0x7fff001fed2c = 0xef;
    *(uint8_t*)0x7fff001fed2b = 0xfb;
    *(uint8_t*)0x7fff001fed2a = 0x69;
    *(uint8_t*)0x7fff001fed29 = 0x79;
    *(uint64_t*)0x7fff001fed28 = v3079;

    // 0x180b57fd9: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xb6;
    *(uint8_t*)0x7fff001fed26 = 0xea;
    *(uint8_t*)0x7fff001fed25 = 0x1;
    *(uint8_t*)0x7fff001fed24 = 0xef;
    *(uint8_t*)0x7fff001fed23 = 0xfb;
    *(uint8_t*)0x7fff001fed22 = 0x69;
    *(uint8_t*)0x7fff001fed21 = 0x79;
    *(uint64_t*)0x7fff001fed20 = v3098;

    // 0x180b57fe4: cmp r8, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b58019: mov qword ptr [rdi + rdx], r8
    *(uint64_t*)0x7fff001fed10 = v3173;

    // 0x180b58041: mov qword ptr [rdx + rax], rdi
    *(uint64_t*)0x7fff001fed10 = v3217;

    // 0x180b5808f: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x97;
    *(uint8_t*)0x7fff001fedce = 0x9d;
    *(uint8_t*)0x7fff001fedcd = 0x50;
    *(uint8_t*)0x7fff001fedcc = 0x76;
    *(uint8_t*)0x7fff001fedcb = 0x21;
    *(uint8_t*)0x7fff001fedca = 0xd7;
    *(uint8_t*)0x7fff001fedc9 = 0xa8;
    *(uint64_t*)0x7fff001fedc8 = v3320;

    // 0x180b580ad: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xdcba555857956267;

    // 0x180b580b4: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3365;

    // 0x180b580c7: cmp r10, r8
    *(bytes<0>*)<sym> = 0xdcba555857956268;

    // 0x180b580e4: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3395;

    // 0x180b5812c: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x180b58164: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x97;
    *(uint8_t*)0x7fff001fedbe = 0x9e;
    *(uint8_t*)0x7fff001fedbd = 0x90;
    *(uint8_t*)0x7fff001fedbc = 0x6e;
    *(uint8_t*)0x7fff001fedbb = 0xb1;
    *(uint8_t*)0x7fff001fedba = 0xfe;
    *(uint8_t*)0x7fff001fedb9 = 0xb1;
    *(uint64_t*)0x7fff001fedb8 = v3568;

    // 0x180b58175: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x68;
    *(uint8_t*)0x7fff001fedc6 = 0x61;
    *(uint8_t*)0x7fff001fedc5 = 0x6f;
    *(uint8_t*)0x7fff001fedc4 = 0x91;
    *(uint8_t*)0x7fff001fedc3 = 0x4e;
    *(uint8_t*)0x7fff001fedc2 = 0x1;
    *(uint8_t*)0x7fff001fedc1 = 0x4e;
    *(uint64_t*)0x7fff001fedc0 = v3589;

    // 0x180b581c7: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x8f;
    *(uint8_t*)0x7fff001fed6e = 0x21;
    *(uint8_t*)0x7fff001fed6d = 0xaa;
    *(uint8_t*)0x7fff001fed6c = 0xa3;
    *(uint8_t*)0x7fff001fed6b = 0xbb;
    *(uint8_t*)0x7fff001fed6a = 0x5c;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v3694;

    // 0x180b581dc: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t326;
    *(uint8_t*)0x7fff001fed76 = t327;
    *(uint8_t*)0x7fff001fed75 = t328;
    *(uint8_t*)0x7fff001fed74 = t329;
    *(uint8_t*)0x7fff001fed73 = t330;
    *(uint8_t*)0x7fff001fed72 = t331;
    *(uint8_t*)0x7fff001fed71 = t332;
    *(uint64_t*)0x7fff001fed70 = v3725;

    // 0x180b5820a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t333;
    *(uint8_t*)0x7fff001fed7e = t334;
    *(uint8_t*)0x7fff001fed7d = t335;
    *(uint8_t*)0x7fff001fed7c = t336;
    *(uint8_t*)0x7fff001fed7b = t337;
    *(uint8_t*)0x7fff001fed7a = t338;
    *(uint8_t*)0x7fff001fed79 = t339;
    *(uint64_t*)0x7fff001fed78 = v3779;

    // 0x180b58301: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4059;

    // 0x180b58345: mov qword ptr [rcx + rbx], r13
    *(uint8_t*)0x7fff001fed17 = 0x97;
    *(uint8_t*)0x7fff001fed16 = 0x9d;
    *(uint8_t*)0x7fff001fed15 = 0x50;
    *(uint8_t*)0x7fff001fed14 = 0x76;
    *(uint8_t*)0x7fff001fed13 = 0x21;
    *(uint8_t*)0x7fff001fed12 = 0xd7;
    *(uint8_t*)0x7fff001fed11 = 0xa8;
    *(uint64_t*)0x7fff001fed10 = v4136;

    // 0x180b5835f: cmp r15, rcx
    *(bytes<0>*)<sym> = t340;

    // 0x180b58392: and r15d, r8d
    *(bytes<0>*)<sym> = t341;

    // 0x180b58398: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t342;
    *(uint8_t*)0x7fff001fed66 = t343;
    *(uint8_t*)0x7fff001fed65 = t344;
    *(uint8_t*)0x7fff001fed64 = t345;
    *(uint8_t*)0x7fff001fed63 = t346;
    *(uint8_t*)0x7fff001fed62 = t347;
    *(uint8_t*)0x7fff001fed61 = t348;
    *(uint64_t*)0x7fff001fed60 = v4231;

    // 0x180b5846b: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4478;

    // 0x180b584b0: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4566;

    // 0x180b58585: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x48;

    // 0x180b5858b: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x5d;
    *(uint8_t*)0x7fff001feda6 = 0x57;
    *(uint8_t*)0x7fff001feda5 = 0x72;
    *(uint8_t*)0x7fff001feda4 = 0x6f;
    *(uint8_t*)0x7fff001feda3 = 0xcb;
    *(uint8_t*)0x7fff001feda2 = 0xd0;
    *(uint8_t*)0x7fff001feda1 = 0x38;
    *(uint64_t*)0x7fff001feda0 = v2822;

    // 0x180b585a9: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4872;

    // 0x180b585b7: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xbe;
    *(uint8_t*)0x7fff001fed86 = 0x7e;
    *(uint8_t*)0x7fff001fed85 = 0xf7;
    *(uint8_t*)0x7fff001fed84 = 0x7f;
    *(uint8_t*)0x7fff001fed83 = 0x5f;
    *(uint8_t*)0x7fff001fed82 = 0xf3;
    *(uint8_t*)0x7fff001fed81 = 0x6e;
    *(uint64_t*)0x7fff001fed80 = v4891;

    // 0x180b58602: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x5f;
    *(uint8_t*)0x7fff001fed9e = 0x80;
    *(uint8_t*)0x7fff001fed9d = 0xbb;
    *(uint8_t*)0x7fff001fed9c = 0xcd;
    *(uint8_t*)0x7fff001fed9b = 0x33;
    *(uint8_t*)0x7fff001fed9a = 0x79;
    *(uint8_t*)0x7fff001fed99 = 0x2d;
    *(uint64_t*)0x7fff001fed98 = v4985;

    // 0x180b5863a: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5047;

    // 0x180b58651: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4889;

    // 0x180b58735: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5348;

    // 0x180b5877c: mov qword ptr [rcx + r12], r11
    *(uint8_t*)0x18031fc4f = 0x0;
    *(uint8_t*)0x18031fc4e = 0x0;
    *(uint8_t*)0x18031fc4d = 0x0;
    *(uint8_t*)0x18031fc4c = 0x0;
    *(uint8_t*)0x18031fc4b = 0x0;
    *(uint8_t*)0x18031fc4a = 0x0;
    *(uint8_t*)0x18031fc49 = 0x0;
    *(uint64_t*)0x18031fc48 = v5418;

    // 0x180b5879a: cmp r15, rax
    *(bytes<0>*)<sym> = t349;

    // 0x180b587b1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5477;

    // 0x180b5884a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t350;
    *(uint8_t*)0x7fff001fee26 = t351;
    *(uint8_t*)0x7fff001fee25 = t352;
    *(uint8_t*)0x7fff001fee24 = t353;
    *(uint8_t*)0x7fff001fee23 = t354;
    *(uint8_t*)0x7fff001fee22 = t355;
    *(uint8_t*)0x7fff001fee21 = t356;
    *(uint64_t*)0x7fff001fee20 = v5643;

    // 0x180b5889d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t357;
    *(uint8_t*)0x7fff001fedf6 = t358;
    *(uint8_t*)0x7fff001fedf5 = t359;
    *(uint8_t*)0x7fff001fedf4 = t360;
    *(uint8_t*)0x7fff001fedf3 = t361;
    *(uint8_t*)0x7fff001fedf2 = t362;
    *(uint8_t*)0x7fff001fedf1 = t363;
    *(uint64_t*)0x7fff001fedf0 = v5778;

    // 0x180b588a5: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5797;

    // 0x180b588d2: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t364;
    *(uint8_t*)0x7fff001fedfe = t365;
    *(uint8_t*)0x7fff001fedfd = t366;
    *(uint8_t*)0x7fff001fedfc = t367;
    *(uint8_t*)0x7fff001fedfb = t368;
    *(uint8_t*)0x7fff001fedfa = t369;
    *(uint8_t*)0x7fff001fedf9 = t370;
    *(uint64_t*)0x7fff001fedf8 = v5852;

    // 0x180b588e7: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t371;
    *(uint8_t*)0x7fff001fedee = t372;
    *(uint8_t*)0x7fff001feded = t373;
    *(uint8_t*)0x7fff001fedec = t374;
    *(uint8_t*)0x7fff001fedeb = t375;
    *(uint8_t*)0x7fff001fedea = t376;
    *(uint8_t*)0x7fff001fede9 = t377;
    *(uint64_t*)0x7fff001fede8 = v5893;

    // 0x180b58a0c: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t378;
    *(uint8_t*)0x7fff001fee46 = t379;
    *(uint8_t*)0x7fff001fee45 = t380;
    *(uint8_t*)0x7fff001fee44 = t381;
    *(uint8_t*)0x7fff001fee43 = t382;
    *(uint8_t*)0x7fff001fee42 = t383;
    *(uint8_t*)0x7fff001fee41 = t384;
    *(uint64_t*)0x7fff001fee40 = v6299;

    // 0x180b58a13: mov qword ptr [rcx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t385;
    *(uint8_t*)0x7fff001fee7e = t386;
    *(uint8_t*)0x7fff001fee7d = t387;
    *(uint8_t*)0x7fff001fee7c = t388;
    *(uint8_t*)0x7fff001fee7b = t389;
    *(uint8_t*)0x7fff001fee7a = t390;
    *(uint8_t*)0x7fff001fee79 = t391;
    *(uint64_t*)0x7fff001fee78 = v6312;

    // 0x180b58a17: mov qword ptr [rcx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t392;
    *(uint8_t*)0x7fff001feebe = t393;
    *(uint8_t*)0x7fff001feebd = t394;
    *(uint8_t*)0x7fff001feebc = t395;
    *(uint8_t*)0x7fff001feebb = t396;
    *(uint8_t*)0x7fff001feeba = t397;
    *(uint8_t*)0x7fff001feeb9 = t398;
    *(uint64_t*)0x7fff001feeb8 = v6053;

    // 0x180b58a1b: mov qword ptr [rcx + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6119;

    // 0x180b58a22: mov qword ptr [rcx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6252;

    // 0x180b58a29: mov qword ptr [rcx + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x60;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x4;
    *(uint64_t*)0x7fff001fef08 = v6230;

    // 0x180b58a30: mov qword ptr [rcx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t399;
    *(uint8_t*)0x7fff001fef36 = t400;
    *(uint8_t*)0x7fff001fef35 = t401;
    *(uint8_t*)0x7fff001fef34 = t402;
    *(uint8_t*)0x7fff001fef33 = t403;
    *(uint8_t*)0x7fff001fef32 = t404;
    *(uint8_t*)0x7fff001fef31 = t405;
    *(uint64_t*)0x7fff001fef30 = v6260;

    // 0x180b58a51: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6411;

    // 0x180b58a7c: mov qword ptr [rcx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xa8;
    *(uint8_t*)0x7fff001fefde = 0xe9;
    *(uint8_t*)0x7fff001fefdd = 0xfd;
    *(uint8_t*)0x7fff001fefdc = 0xd1;
    *(uint8_t*)0x7fff001fefdb = 0x84;
    *(uint8_t*)0x7fff001fefda = 0xdd;
    *(uint8_t*)0x7fff001fefd9 = 0x98;
    *(uint64_t*)0x7fff001fefd8 = v6451;

    // 0x180b58a97: mov qword ptr [rcx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6482;

    // 0x1803d05cd: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5;
    *(uint64_t*)0x7fff001fee38 = 0x1803d05d2;

    // 0x1803d05da: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x5;
    *(uint64_t*)0x7fff001feff8 = 0x1803d05df;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t406;
    *(uint8_t*)0x7fff001feff6 = t407;
    *(uint8_t*)0x7fff001feff5 = t408;
    *(uint8_t*)0x7fff001feff4 = t409;
    *(uint8_t*)0x7fff001feff3 = t410;
    *(uint8_t*)0x7fff001feff2 = t411;
    *(uint8_t*)0x7fff001feff1 = t412;
    *(uint64_t*)0x7fff001feff0 = v6783;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t413;
    *(uint8_t*)0x7fff001fefee = t414;
    *(uint8_t*)0x7fff001fefed = t415;
    *(uint8_t*)0x7fff001fefec = t416;
    *(uint8_t*)0x7fff001fefeb = t417;
    *(uint8_t*)0x7fff001fefea = t418;
    *(uint8_t*)0x7fff001fefe9 = t419;
    *(uint64_t*)0x7fff001fefe8 = v6741;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t420;
    *(uint8_t*)0x7fff001fefe6 = t421;
    *(uint8_t*)0x7fff001fefe5 = t422;
    *(uint8_t*)0x7fff001fefe4 = t423;
    *(uint8_t*)0x7fff001fefe3 = t424;
    *(uint8_t*)0x7fff001fefe2 = t425;
    *(uint8_t*)0x7fff001fefe1 = t426;
    *(uint64_t*)0x7fff001fefe0 = v6775;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6769;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t427;
```
