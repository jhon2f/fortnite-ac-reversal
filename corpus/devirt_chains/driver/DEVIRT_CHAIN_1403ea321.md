# Devirtualized pseudocode — chain driver_1403ea321

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ea321` |
| seed | `0xbcd03df6f38361f` |
| insns_emulated | `1419` |
| expected_insns | `3742` |
| halt_reason | `cpu_fault=3 (disasm='rdmsr' va=0x1404479b0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1404479b0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1182 |
| raw mem_writes | 1944 |
| stmts after lifting | 3126 |
| constant-only writes before fold | 1379 |
| constant-only writes after fold  | 1379 |
| byte-stores coalesced | 180 |
| stmts killed by DCE | 952 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x1404479a0
   rcx = 0xffffffff
   rdx = 0x72304b57f866cc5d
   r12 = 0x7fff001fee10
   r13 = 0x1bf67f4e
   rsp = 0x7fff001fee08
   rip = 0x1404479b0
```

## CSE common sub-expressions

```
    t1 = (v2799 ^ v2797)
    t2 = (v2801 * v2797)
    t3 = (v2812 >> 0x3c)
    t4 = (v2821 >> 0x20)
    t5 = (v2823 >> (zext<64>(extract<7:0>(v2814)) & 0x3f))
    t6 = (v2830 ^ v2808)
    t7 = (v2837 * v2797)
    t8 = (v2850 ^ v2848)
    t9 = (v2852 * v2848)
   t10 = (v2863 >> 0x3c)
   t11 = (v2872 >> 0x20)
   t12 = (v2874 >> (zext<64>(extract<7:0>(v2865)) & 0x3f))
   t13 = (v2881 ^ v2859)
   t14 = (v2888 * v2848)
   t15 = (v2895 ^ v2844)
   t16 = (v2906 + v2899)
   t17 = (v2918 ^ v2916)
   t18 = (v2920 * v2916)
   t19 = (v2931 >> 0x3c)
   t20 = (v2940 >> 0x20)
   t21 = (v2942 >> (zext<64>(extract<7:0>(v2933)) & 0x3f))
   t22 = (v2949 ^ v2927)
   t23 = (v2956 * v2916)
   t24 = (v2963 ^ v2844)
   t25 = (v2978 ^ v2976)
   t26 = (v2980 * v2976)
   t27 = (v2991 >> 0x3c)
   t28 = (v3000 >> 0x20)
   t29 = (v3002 >> (zext<64>(extract<7:0>(v2993)) & 0x3f))
   t30 = (v2974 ^ v2967)
   t31 = (v3009 ^ v2987)
   t32 = (v3023 * v2976)
   t33 = (v3030 ^ v2844)
   t34 = (v3041 ^ v3034)
   t35 = (v3043 | v3016)
   t36 = concat(0x0, ((v3062 == 1) ? 0x1 : 0x0))
   t37 = (v2795 ^ v3066)
   t38 = (v3068 * v3066)
   t39 = (v3079 >> 0x3c)
   t40 = (v3088 >> 0x20)
   t41 = (v3090 >> (zext<64>(extract<7:0>(v3081)) & 0x3f))
   t42 = (v3097 ^ v3075)
   t43 = (v3108 * v3066)
   t44 = (v3115 ^ v2844)
   t45 = concat(0x0, ((v3141 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3145)
   t47 = (v3146 * v2908)
   t48 = (v3157 + v3153)
   t49 = (v3197 - v3153)
   t50 = (v3213 ^ v3211)
   t51 = (v3215 * v3211)
   t52 = (v3226 >> 0x3c)
   t53 = (v3235 >> 0x20)
   t54 = (v3237 >> (zext<64>(extract<7:0>(v3228)) & 0x3f))
   t55 = (v3253 ^ v3251)
   t56 = (v3255 * v3251)
   t57 = (v3266 >> 0x3c)
   t58 = (v3275 >> 0x20)
   t59 = (v3277 >> (zext<64>(extract<7:0>(v3268)) & 0x3f))
   t60 = (v3244 ^ v3222)
   t61 = (v3291 * v3211)
   t62 = (v3284 ^ v3262)
   t63 = (v3302 * v3251)
   t64 = (v3309 ^ v3298)
   t65 = (v3320 ^ v3313)
   t66 = (v3331 ^ v3329)
   t67 = (v3333 * v3329)
   t68 = (v3344 >> 0x3c)
   t69 = (v3353 >> 0x20)
   t70 = (v3355 >> (zext<64>(extract<7:0>(v3346)) & 0x3f))
   t71 = (v3362 ^ v3340)
   t72 = (v3369 * v3329)
   t73 = (v3376 ^ v3298)
   t74 = (v3387 ^ v3380)
   t75 = (v3389 | v3322)
   t76 = concat(extract<63:8>(v3396), ((v3401 == 1) ? 0x1 : 0x0))
   t77 = (v3414 ^ v3412)
   t78 = (v3416 * v3412)
   t79 = (v3427 >> 0x3c)
   t80 = (v3436 >> 0x20)
   t81 = (v3438 >> (zext<64>(extract<7:0>(v3429)) & 0x3f))
   t82 = (v3445 ^ v3423)
   t83 = (v3452 * v3412)
   t84 = (v3459 ^ v3298)
   t85 = concat(0x0, ((v3485 == 1) ? 0x1 : 0x0))
   t86 = (v3104 ^ v3498)
   t87 = (v3500 * v3498)
   t88 = (v3511 >> 0x3c)
   t89 = (v3520 >> 0x20)
   t90 = (v3522 >> (zext<64>(extract<7:0>(v3513)) & 0x3f))
   t91 = (v3529 ^ v3507)
   t92 = (v3536 * v3498)
   t93 = (v3543 ^ v3298)
   t94 = (v3547 - v3153)
   t95 = (v3570 + v3562)
   t96 = (v3588 + v3580)
   t97 = (v3619 - v3610)
   t98 = (v3697 + v3159)
   t99 = (v3740 + v3602)
  t100 = zext<?>(v3793)
  t101 = zext<?>(v3908)
  t102 = zext<?>(v3985)
  t103 = zext<?>(v4100)
  t104 = zext<?>(v4329)
  t105 = zext<?>(v4368)
  t106 = zext<?>(v4407)
  t107 = zext<?>(v4484)
  t108 = zext<?>(v4599)
  t109 = zext<?>(v4676)
  t110 = (v4812 + v4810)
  t111 = (v4859 + v4810)
  t112 = (v4814 + 0x140003dc3)
  t113 = (v4888 + v4880)
  t114 = (v4952 ^ v4950)
  t115 = (v5027 - v4954)
  t116 = concat(0x0, (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, (((~(v5392) & ~(v5396)) == 1) ? 0x1 : 0x0))
  t118 = concat(0x0, ((v5411 == 1) ? 0x1 : 0x0))
  t119 = (v5421 | v5379)
  t120 = (v5443 - v4954)
  t121 = (v5459 * v5434)
  t122 = (v4954 + v4922)
  t123 = (v5479 + v5467)
  t124 = (v5495 ^ v4950)
  t125 = (v5517 + v5497)
  t126 = (v5533 + v5525)
  t127 = (v5554 ^ v5417)
  t128 = (v5576 + v5567)
  t129 = (v5603 ^ v5417)
  t130 = (v5612 + v5605)
  t131 = (v5633 ^ v5417)
  t132 = (v5655 + v5635)
  t133 = (v5675 ^ v5673)
  t134 = (v5679 * v5673)
  t135 = (v5690 >> 0x3c)
  t136 = (v5699 >> 0x20)
  t137 = (v5701 >> (zext<64>(extract<7:0>(v5692)) & 0x3f))
  t138 = (v5715 + v5663)
  t139 = (v5708 ^ v5686)
  t140 = (v5727 * v5673)
  t141 = (v5740 ^ v5738)
  t142 = (v5742 * v5738)
  t143 = (v5753 >> 0x3c)
  t144 = (v5762 >> 0x20)
  t145 = (v5764 >> (zext<64>(extract<7:0>(v5755)) & 0x3f))
  t146 = (v5780 ^ v5778)
  t147 = (v5782 * v5778)
  t148 = (v5793 >> 0x3c)
  t149 = (v5804 >> 0x20)
  t150 = (v5806 >> (zext<64>(extract<7:0>(v5795)) & 0x3f))
  t151 = (v5771 ^ v5749)
  t152 = (v5820 * v5738)
  t153 = (v5813 ^ v5789)
  t154 = (v5831 * v5778)
  t155 = (v5853 * v5379)
  t156 = (v5870 - v5872)
  t157 = (v5874 * v5379)
  t158 = (v5725 * v5379)
  t159 = (v5827 ^ v5734)
  t160 = (v5919 + v5901)
  t161 = (v5838 ^ v5734)
  t162 = concat(0x0, ((v5944 == 1) ? 0x1 : 0x0))
  t163 = (v5965 ^ v5952)
  t164 = (v5967 * v5952)
  t165 = (v5978 >> 0x3c)
  t166 = (v5987 >> 0x20)
  t167 = (v5989 >> (zext<64>(extract<7:0>(v5980)) & 0x3f))
  t168 = (v5996 ^ v5974)
  t169 = (v6003 * v5952)
  t170 = (v6010 ^ v5734)
  t171 = concat(0x0, ((v6036 == 1) ? 0x1 : 0x0))
  t172 = (v6049 ^ v6047)
  t173 = (v6051 * v6047)
  t174 = (v6062 >> 0x3c)
  t175 = (v6071 >> 0x20)
  t176 = (v6073 >> (zext<64>(extract<7:0>(v6064)) & 0x3f))
  t177 = (v6080 ^ v6058)
  t178 = (v6087 * v6047)
  t179 = (v6094 ^ v5734)
  t180 = zext<?>(v6105)
  t181 = concat(extract<63:8>(v6106), (((v6036 == 1) ? 0x1 : 0x0) & ((v5944 == 1) ? 0x1 : 0x0)))
  t182 = concat(0x0, ((v6130 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v6134)
  t184 = zext<?>(v6249)
  t185 = zext<?>(v6252)
  t186 = (v5921 * v6253)
  t187 = concat(extract<63:8>(v5677), 0x0)
  t188 = zext<?>(v6567)
  t189 = concat(extract<63:8>(v6568), 0x0)
  t190 = (v6681 - v6271)
  t191 = (v6691 + v6683)
  t192 = zext<?>(v6806)
  t193 = zext<?>(v6809)
  t194 = zext<?>(v6812)
  t195 = (v6831 - v6765)
  t196 = (v6833 * v6813)
  t197 = (v6791 - v6765)
  t198 = (v6845 - v6841)
  t199 = (v6861 + v6853)
  t200 = (v6877 ^ v6873)
  t201 = (v6879 * v6873)
  t202 = (v6890 >> 0x3c)
  t203 = (v6899 >> 0x20)
  t204 = (v6901 >> (zext<64>(extract<7:0>(v6892)) & 0x3f))
  t205 = (v6917 ^ v6915)
  t206 = (v6919 * v6915)
  t207 = (v6930 >> 0x3c)
  t208 = (v6939 >> 0x20)
  t209 = (v6941 >> (zext<64>(extract<7:0>(v6932)) & 0x3f))
  t210 = (v6908 ^ v6886)
  t211 = (v6955 * v6873)
  t212 = (v6948 ^ v6926)
  t213 = (v6966 * v6915)
  t214 = (v6973 ^ v6962)
  t215 = concat(0x0, ((v7023 == 1) ? 0x1 : 0x0))
  t216 = (v7029 ^ v7027)
  t217 = (v7031 * v7027)
  t218 = (v7042 >> 0x3c)
  t219 = (v7051 >> 0x20)
  t220 = (v7053 >> (zext<64>(extract<7:0>(v7044)) & 0x3f))
  t221 = (v7060 ^ v7038)
  t222 = (v7067 * v7027)
  t223 = zext<?>(v7078)
  t224 = (v7074 ^ v6962)
  t225 = concat(0x0, ((v7108 == 1) ? 0x1 : 0x0))
  t226 = (v7114 ^ v7112)
  t227 = (v7116 * v7112)
  t228 = (v7127 >> 0x3c)
  t229 = (v7136 >> 0x20)
  t230 = (v7138 >> (zext<64>(extract<7:0>(v7129)) & 0x3f))
  t231 = (v7145 ^ v7123)
  t232 = (v7152 * v7112)
  t233 = (v7159 ^ v6962)
  t234 = concat(0x0, ((v7178 == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v7184)
  t236 = zext<?>(v7192)
  t237 = (v7215 ^ v7213)
  t238 = (v7217 * v7213)
  t239 = (v7228 >> 0x3c)
  t240 = (v7237 >> 0x20)
  t241 = (v7239 >> (zext<64>(extract<7:0>(v7230)) & 0x3f))
  t242 = (v7246 ^ v7224)
  t243 = (v7253 * v7213)
  t244 = (v7260 ^ v6962)
  t245 = (v7282 - v6765)
  t246 = (v7284 - v6841)
  t247 = (v7319 + v7311)
  t248 = (v7321 * v7200)
  t249 = (v7333 + v6765)
  t250 = (v7346 + v7329)
  t251 = (v7356 - v7348)
  t252 = (v7370 ^ v7366)
  t253 = (v7372 * v7366)
  t254 = (v7383 >> 0x3c)
  t255 = (v7392 >> 0x20)
  t256 = (v7394 >> (zext<64>(extract<7:0>(v7385)) & 0x3f))
  t257 = (v7401 ^ v7379)
  t258 = (v7417 ^ v7415)
  t259 = (v7419 * v7415)
  t260 = (v7430 >> 0x3c)
  t261 = (v7439 >> 0x20)
  t262 = (v7441 >> (zext<64>(extract<7:0>(v7432)) & 0x3f))
  t263 = (v7408 * v7366)
  t264 = (v7448 ^ v7426)
  t265 = (v7459 * v7415)
  t266 = zext<?>(v7472)
  t267 = concat(extract<63:8>(v7473), ((((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6804)))
  t268 = zext<?>(v7483)
  t269 = (v7358 * v7484)
  t270 = (v7466 ^ v7455)
  t271 = concat(0x0, ((v7523 == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v7527)
  t273 = (v7539 ^ v7537)
  t274 = (v7541 * v7537)
  t275 = (v7552 >> 0x3c)
  t276 = (v7561 >> 0x20)
  t277 = (v7563 >> (zext<64>(extract<7:0>(v7554)) & 0x3f))
  t278 = (v7570 ^ v7548)
  t279 = (v7594 * v7537)
  t280 = (v7601 ^ v7455)
  t281 = concat(0x0, ((v7627 == 1) ? 0x1 : 0x0))
  t282 = (v7633 ^ v7631)
  t283 = (v7635 * v7631)
  t284 = (v7646 >> 0x3c)
  t285 = (v7655 >> 0x20)
  t286 = (v7657 >> (zext<64>(extract<7:0>(v7648)) & 0x3f))
  t287 = (v7664 ^ v7642)
  t288 = (v7671 * v7631)
  t289 = (v7678 ^ v7455)
  t290 = concat(0x0, ((v7704 == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v7708)
  t292 = concat(extract<63:8>(v7709), (((v7627 == 1) ? 0x1 : 0x0) & ((v7523 == 1) ? 0x1 : 0x0)))
  t293 = zext<?>(v7718)
  t294 = zext<?>(v7733)
  t295 = zext<?>(v7736)
  t296 = (v7368 ^ v7744)
  t297 = (v7746 * v7744)
  t298 = (v7757 >> 0x3c)
  t299 = (v7766 >> 0x20)
  t300 = (v7768 >> (zext<64>(extract<7:0>(v7759)) & 0x3f))
  t301 = zext<?>(v7783)
  t302 = zext<?>(v7786)
  t303 = (v7775 ^ v7753)
  t304 = (v7794 * v7744)
  t305 = (v7801 ^ v7455)
  t306 = (v7823 - v6765)
  t307 = (v7825 - v6841)
  t308 = (v7841 - v7329)
  t309 = (v7849 - v7497)
  t310 = (v7865 + v7857)
  t311 = (v6765 + v6389)
  t312 = (v7875 + v7333)
  t313 = (v7883 + v7329)
  t314 = (v7891 + v7497)
  t315 = (v7907 + v7899)
  t316 = (v7867 * v7787)
  t317 = (v7909 + v7917)
  t318 = (v7942 ^ v7944)
  t319 = (v7946 - v7953)
  t320 = (v7963 + v7955)
  t321 = (v7973 | v7484)
  t322 = (v7965 * v7975)
  t323 = (v7982 + v7953)
  t324 = (v8018 ^ v7944)
  t325 = (v8027 + v8020)
  t326 = (v8029 * v7975)
  t327 = (v8037 + v4922)
  t328 = zext<?>(v8071)
  t329 = concat(extract<63:8>(v8072), (extract<7:0>(v7944) ^ 0xbd))
  t330 = concat(extract<63:8>(v8072), ((extract<7:0>(v7944) ^ 0xbd) + 0xc3))
  t331 = zext<?>(v8099)
  t332 = (v8100 | v8091)
  t333 = (v8237 - v8102)
  t334 = (v8253 * v8239)
  t335 = (v8384 - v8102)
  t336 = (v8102 + v8302)
  t337 = -(v8411)
  t338 = (v8426 * v8445)
  t339 = (v8403 - v8447)
  t340 = (v8462 - v8302)
  t341 = (v8489 | v8445)
  t342 = (v8491 | v7975)
  t343 = (v8507 | v8498)
  t344 = (v8521 - v4937)
  t345 = (v8531 * v8523)
  t346 = (v8553 ^ v7944)
  t347 = (v8562 + v8555)
  t348 = zext<?>(v8592)
  t349 = concat(extract<63:8>(v8593), (((v6130 == 1) ? 0x1 : 0x0) & ((v5944 == 1) ? 0x1 : 0x0)))
  t350 = zext<?>(v8603)
  t351 = zext<?>(v8606)
  t352 = zext<?>(v8609)
  t353 = (v8617 + v5642)
  t354 = (v8638 + v8619)
  t355 = (v8640 + v5901)
  t356 = (v8658 + v8619)
  t357 = (v8660 + v6663)
  t358 = (v8676 + v8619)
  t359 = zext<?>(v8686)
  t360 = zext<?>(v8689)
  t361 = zext<?>(v8698)
  t362 = zext<?>(v8703)
  t363 = (v8678 >> 0x20)
  t364 = (v8656 >> 0x20)
  t365 = zext<?>(v8737)
  t366 = zext<?>(v8746)
  t367 = zext<?>(v8751)
  t368 = zext<?>(v8771)
  t369 = zext<?>(v8774)
  t370 = (v8668 >> 0x20)
  t371 = zext<?>(v8796)
  t372 = zext<?>(v8827)
  t373 = zext<?>(v8853)
  t374 = zext<?>(v8862)
  t375 = zext<?>(v8867)
  t376 = zext<?>(v8870)
  t377 = zext<?>(v8885)
  t378 = zext<?>(v8893)
  t379 = zext<?>(v8906)
  t380 = zext<?>(v8915)
  t381 = zext<?>(v8922)
  t382 = (v8564 >> 0x20)
  t383 = zext<?>(v8945)
  t384 = zext<?>(v8954)
  t385 = zext<?>(v8959)
  t386 = zext<?>(v8977)
  t387 = zext<?>(v8986)
  t388 = zext<?>(v8991)
  t389 = (v9002 ^ v7944)
  t390 = (v9011 + v9004)
  t391 = (v9021 + v9023)
  t392 = (v9025 + v6784)
  t393 = (v9041 + v9023)
  t394 = (v9043 + v7264)
  t395 = zext<?>(v9059)
  t396 = zext<?>(v9064)
  t397 = zext<?>(v9094)
  t398 = (v9013 >> 0x20)
  t399 = zext<?>(v9115)
  t400 = zext<?>(v9145)
  t401 = zext<?>(v9163)
  t402 = zext<?>(v9185)
  t403 = zext<?>(v9224)
  t404 = zext<?>(v9227)
  t405 = zext<?>(v9246)
  t406 = (v9033 >> 0x20)
  t407 = zext<?>(v9266)
  t408 = zext<?>(v9285)
  t409 = zext<?>(v9325)
  t410 = zext<?>(v9344)
  t411 = zext<?>(v9360)
  t412 = zext<?>(v9377)
  t413 = zext<?>(v9393)
  t414 = zext<?>(v9396)
  t415 = zext<?>(v9413)
  t416 = zext<?>(v9430)
  t417 = (v9051 >> 0x20)
  t418 = zext<?>(v9444)
  t419 = zext<?>(v9461)
  t420 = zext<?>(v9478)
  t421 = (v9435 | v9499)
  t422 = (v9508 - v9510)
  t423 = (v9520 * v9501)
  t424 = (v9510 + v8411)
  t425 = (v9540 + v9528)
  t426 = (v9569 - v9571)
  t427 = (v9573 * v9499)
  t428 = (v9581 + v9571)
  t429 = (v8538 + v9304)
  t430 = zext<?>(v9621)
  t431 = zext<?>(v9629)
  t432 = zext<?>(v9632)
  t433 = zext<?>(v9640)
  t434 = (v9655 + v9657)
  t435 = (v9659 + v7805)
  t436 = (v9675 + v9657)
  t437 = (v9677 + 0x3bf9d)
  t438 = zext<?>(v9693)
  t439 = zext<?>(v9698)
  t440 = zext<?>(v9719)
  t441 = zext<?>(v9728)
  t442 = zext<?>(v9740)
  t443 = zext<?>(v9743)
  t444 = zext<?>(v9760)
  t445 = zext<?>(v9769)
  t446 = zext<?>(v9778)
  t447 = (v9685 >> 0x20)
  t448 = zext<?>(v9792)
  t449 = zext<?>(v9813)
  t450 = zext<?>(v9830)
  t451 = zext<?>(v9839)
  t452 = (v9667 >> 0x20)
  t453 = zext<?>(v9851)
  t454 = zext<?>(v9868)
  t455 = zext<?>(v9885)
  t456 = zext<?>(v9894)
  t457 = zext<?>(v9905)
  t458 = zext<?>(v9910)
  t459 = zext<?>(v9920)
  t460 = zext<?>(v9930)
  t461 = zext<?>(v9949)
  t462 = zext<?>(v9958)
  t463 = zext<?>(v9967)
  t464 = zext<?>(v9980)
  t465 = zext<?>(v9989)
  t466 = zext<?>(v10017)
  t467 = zext<?>(v10026)
  t468 = zext<?>(v10035)
  t469 = zext<?>(v10063)
  t470 = zext<?>(v10080)
  t471 = zext<?>(v10089)
  t472 = zext<?>(v10098)
  t473 = zext<?>(v10126)
  t474 = zext<?>(v10143)
  t475 = (v10159 + v10161)
  t476 = (v10163 + 0x44520)
  t477 = concat(extract<63:8>(v10192), ~(extract<7:0>(v10192)))
  t478 = zext<?>(v10197)
  t479 = zext<?>(v10200)
  t480 = (v5421 | v9342)
  t481 = (v10208 | v10201)
  t482 = (v10226 * v10217)
  t483 = (v10238 * v10217)
  t484 = (v10244 + v10240)
  t485 = (v10246 * v7975)
  t486 = (v10234 + v5642)
  t487 = (v10258 + v10254)
  t488 = (v10274 + v10266)
  t489 = (v10276 + v7921)
  t490 = concat(v10108, v10109, v10110, v10111, v10045, v10046, v10047, v10048)
  t491 = extract<63:56>(v2048)
  t492 = extract<55:48>(v2048)
  t493 = extract<47:40>(v2048)
  t494 = extract<39:32>(v2048)
  t495 = extract<31:24>(v2048)
  t496 = extract<23:16>(v2048)
  t497 = extract<15:8>(v2048)
  t498 = extract<63:56>(v2050)
  t499 = extract<55:48>(v2050)
  t500 = extract<47:40>(v2050)
  t501 = extract<39:32>(v2050)
  t502 = extract<31:24>(v2050)
  t503 = extract<23:16>(v2050)
  t504 = extract<15:8>(v2050)
  t505 = extract<63:56>(v2054)
  t506 = extract<55:48>(v2054)
  t507 = extract<47:40>(v2054)
  t508 = extract<39:32>(v2054)
  t509 = extract<31:24>(v2054)
  t510 = extract<23:16>(v2054)
  t511 = extract<15:8>(v2054)
  t512 = extract<63:56>(v2058)
  t513 = extract<55:48>(v2058)
  t514 = extract<47:40>(v2058)
  t515 = extract<39:32>(v2058)
  t516 = extract<31:24>(v2058)
  t517 = extract<23:16>(v2058)
  t518 = extract<15:8>(v2058)
  t519 = extract<63:56>(v2056)
  t520 = extract<55:48>(v2056)
  t521 = extract<47:40>(v2056)
  t522 = extract<39:32>(v2056)
  t523 = extract<31:24>(v2056)
  t524 = extract<23:16>(v2056)
  t525 = extract<15:8>(v2056)
  t526 = extract<63:56>(v2051)
  t527 = extract<55:48>(v2051)
  t528 = extract<47:40>(v2051)
  t529 = extract<39:32>(v2051)
  t530 = extract<31:24>(v2051)
  t531 = extract<23:16>(v2051)
  t532 = extract<15:8>(v2051)
  t533 = extract<63:56>(v2053)
  t534 = extract<55:48>(v2053)
  t535 = extract<47:40>(v2053)
  t536 = extract<39:32>(v2053)
  t537 = extract<31:24>(v2053)
  t538 = extract<23:16>(v2053)
  t539 = extract<15:8>(v2053)
  t540 = extract<63:56>(v2055)
  t541 = extract<55:48>(v2055)
  t542 = extract<47:40>(v2055)
  t543 = extract<39:32>(v2055)
  t544 = extract<31:24>(v2055)
  t545 = extract<23:16>(v2055)
  t546 = extract<15:8>(v2055)
  t547 = extract<63:56>(v2057)
  t548 = extract<55:48>(v2057)
  t549 = extract<47:40>(v2057)
  t550 = extract<39:32>(v2057)
  t551 = extract<31:24>(v2057)
  t552 = extract<23:16>(v2057)
  t553 = extract<15:8>(v2057)
  t554 = extract<63:56>(v2403)
  t555 = extract<55:48>(v2403)
  t556 = extract<47:40>(v2403)
  t557 = extract<39:32>(v2403)
  t558 = extract<31:24>(v2403)
  t559 = extract<23:16>(v2403)
  t560 = extract<15:8>(v2403)
  t561 = extract<63:56>(v2059)
  t562 = extract<55:48>(v2059)
  t563 = extract<47:40>(v2059)
  t564 = extract<39:32>(v2059)
  t565 = extract<31:24>(v2059)
  t566 = extract<23:16>(v2059)
  t567 = extract<15:8>(v2059)
  t568 = extract<63:56>(v2049)
  t569 = extract<55:48>(v2049)
  t570 = extract<47:40>(v2049)
  t571 = extract<39:32>(v2049)
  t572 = extract<31:24>(v2049)
  t573 = extract<23:16>(v2049)
  t574 = extract<15:8>(v2049)
  t575 = (v3119 - v3126)
  t576 = (extract<31:0>(v3143) & extract<31:0>(v3064))
  t577 = (v3463 - v3470)
  t578 = extract<63:56>(v3602)
  t579 = extract<55:48>(v3602)
  t580 = extract<47:40>(v3602)
  t581 = extract<39:32>(v3602)
  t582 = extract<31:24>(v3602)
  t583 = extract<23:16>(v3602)
  t584 = extract<15:8>(v3602)
  t585 = extract<63:56>(v3633)
  t586 = extract<55:48>(v3633)
  t587 = extract<47:40>(v3633)
  t588 = extract<39:32>(v3633)
  t589 = extract<31:24>(v3633)
  t590 = extract<23:16>(v3633)
  t591 = extract<15:8>(v3633)
  t592 = extract<63:56>(v3705)
  t593 = extract<55:48>(v3705)
  t594 = extract<47:40>(v3705)
  t595 = extract<39:32>(v3705)
  t596 = extract<31:24>(v3705)
  t597 = extract<23:16>(v3705)
  t598 = extract<15:8>(v3705)
  t599 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v3644, v3645, v3646, v3647, v3648, v3649, v3650, v3651)
  t600 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t601 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t602 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t603 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t604 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v2461, v2462, v2463, v2464, v2465, v2466, v2467, v2468)
  t605 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t606 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v3655, v3656, v3657, v3658, v3659, v3660, v3661, v3662)
  t607 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t608 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t609 = extract<63:56>(v4814)
  t610 = extract<55:48>(v4814)
  t611 = extract<47:40>(v4814)
  t612 = extract<39:32>(v4814)
  t613 = extract<31:24>(v4814)
  t614 = extract<23:16>(v4814)
  t615 = extract<15:8>(v4814)
  t616 = extract<63:56>(v4861)
  t617 = extract<55:48>(v4861)
  t618 = extract<47:40>(v4861)
  t619 = extract<39:32>(v4861)
  t620 = extract<31:24>(v4861)
  t621 = extract<23:16>(v4861)
  t622 = extract<15:8>(v4861)
  t623 = extract<63:56>(v3756)
  t624 = extract<55:48>(v3756)
  t625 = extract<47:40>(v3756)
  t626 = extract<39:32>(v3756)
  t627 = extract<31:24>(v3756)
  t628 = extract<23:16>(v3756)
  t629 = extract<15:8>(v3756)
  t630 = (v4950 - v5362)
  t631 = (v4950 - v5381)
  t632 = (((~(v5392) & ~(v5396)) == 1) ? 0x1 : 0x0)
  t633 = extract<31:0>(v5398)
  t634 = (v4950 - v5407)
  t635 = extract<63:56>(v5535)
  t636 = extract<55:48>(v5535)
  t637 = extract<47:40>(v5535)
  t638 = extract<39:32>(v5535)
  t639 = extract<31:24>(v5535)
  t640 = extract<23:16>(v5535)
  t641 = extract<15:8>(v5535)
  t642 = extract<63:56>(v5417)
  t643 = extract<55:48>(v5417)
  t644 = extract<47:40>(v5417)
  t645 = extract<39:32>(v5417)
  t646 = extract<31:24>(v5417)
  t647 = extract<23:16>(v5417)
  t648 = extract<15:8>(v5417)
  t649 = extract<63:56>(v5584)
  t650 = extract<55:48>(v5584)
  t651 = extract<47:40>(v5584)
  t652 = extract<39:32>(v5584)
  t653 = extract<31:24>(v5584)
  t654 = extract<23:16>(v5584)
  t655 = extract<15:8>(v5584)
  t656 = extract<63:56>(v5614)
  t657 = extract<55:48>(v5614)
  t658 = extract<47:40>(v5614)
  t659 = extract<39:32>(v5614)
  t660 = extract<31:24>(v5614)
  t661 = extract<23:16>(v5614)
  t662 = extract<15:8>(v5614)
  t663 = extract<63:56>(v5855)
  t664 = extract<55:48>(v5855)
  t665 = extract<47:40>(v5855)
  t666 = extract<39:32>(v5855)
  t667 = extract<31:24>(v5855)
  t668 = extract<23:16>(v5855)
  t669 = extract<15:8>(v5855)
  t670 = extract<63:56>(v5886)
  t671 = extract<55:48>(v5886)
  t672 = extract<47:40>(v5886)
  t673 = extract<39:32>(v5886)
  t674 = extract<31:24>(v5886)
  t675 = extract<23:16>(v5886)
  t676 = extract<15:8>(v5886)
  t677 = extract<63:56>(v5901)
  t678 = extract<55:48>(v5901)
  t679 = extract<47:40>(v5901)
  t680 = extract<39:32>(v5901)
  t681 = extract<31:24>(v5901)
  t682 = extract<23:16>(v5901)
  t683 = extract<15:8>(v5901)
  t684 = (v5929 - v5936)
  t685 = ((v5944 == 1) ? 0x1 : 0x0)
  t686 = extract<63:56>(v5677)
  t687 = extract<55:48>(v5677)
  t688 = extract<47:40>(v5677)
  t689 = extract<39:32>(v5677)
  t690 = extract<31:24>(v5677)
  t691 = extract<23:16>(v5677)
  t692 = extract<15:8>(v5677)
  t693 = (v6014 - v6021)
  t694 = extract<31:0>(v6038)
  t695 = (v6098 - v6115)
  t696 = extract<31:0>(v6132)
  t697 = ((v6130 == 1) ? 0x1 : 0x0)
  t698 = (((v6036 == 1) ? 0x1 : 0x0) & ((v5944 == 1) ? 0x1 : 0x0))
  t699 = zext<?>(v6248)
  t700 = (v6249 & v6134)
  t701 = extract<63:56>(v6253)
  t702 = extract<55:48>(v6253)
  t703 = extract<47:40>(v6253)
  t704 = extract<39:32>(v6253)
  t705 = extract<31:24>(v6252)
  t706 = extract<23:16>(v6252)
  t707 = extract<15:8>(v6252)
  t708 = extract<63:56>(v6389)
  t709 = extract<55:48>(v6389)
  t710 = extract<47:40>(v6389)
  t711 = extract<39:32>(v6389)
  t712 = extract<31:24>(v6389)
  t713 = extract<23:16>(v6389)
  t714 = extract<15:8>(v6389)
  t715 = extract<63:56>(v6402)
  t716 = extract<55:48>(v6402)
  t717 = extract<47:40>(v6402)
  t718 = extract<39:32>(v6402)
  t719 = extract<31:24>(v6402)
  t720 = extract<23:16>(v6402)
  t721 = extract<15:8>(v6402)
  t722 = extract<63:56>(v6428)
  t723 = extract<55:48>(v6428)
  t724 = extract<47:40>(v6428)
  t725 = extract<39:32>(v6428)
  t726 = extract<31:24>(v6428)
  t727 = extract<23:16>(v6428)
  t728 = extract<15:8>(v6428)
  t729 = extract<63:56>(v6441)
  t730 = extract<55:48>(v6441)
  t731 = extract<47:40>(v6441)
  t732 = extract<39:32>(v6441)
  t733 = extract<31:24>(v6441)
  t734 = extract<23:16>(v6441)
  t735 = extract<15:8>(v6441)
  t736 = extract<63:56>(v6543)
  t737 = extract<55:48>(v6543)
  t738 = extract<47:40>(v6543)
  t739 = extract<39:32>(v6543)
  t740 = extract<31:24>(v6543)
  t741 = extract<23:16>(v6543)
  t742 = extract<15:8>(v6543)
  t743 = extract<31:0>(v6469)
  t744 = extract<31:0>(v6804)
  t745 = (v6806 & v6809)
  t746 = extract<63:56>(v6813)
  t747 = extract<55:48>(v6813)
  t748 = extract<47:40>(v6813)
  t749 = extract<39:32>(v6813)
  t750 = extract<31:24>(v6812)
  t751 = extract<23:16>(v6812)
  t752 = extract<15:8>(v6812)
  t753 = (v7001 - v7008)
  t754 = (extract<31:0>(v7025) & v6809)
  t755 = (v7086 - v7093)
  t756 = (v7163 - v7170)
  t757 = (extract<31:0>(v7182) & extract<31:0>(v7110))
  t758 = (v7184 & v7078)
  t759 = extract<63:56>(v7193)
  t760 = extract<55:48>(v7193)
  t761 = extract<47:40>(v7193)
  t762 = extract<39:32>(v7193)
  t763 = extract<31:24>(v7192)
  t764 = extract<23:16>(v7192)
  t765 = extract<15:8>(v7192)
  t766 = extract<63:56>(v7264)
  t767 = extract<55:48>(v7264)
  t768 = extract<47:40>(v7264)
  t769 = extract<39:32>(v7264)
  t770 = extract<31:24>(v7264)
  t771 = extract<23:16>(v7264)
  t772 = extract<15:8>(v7264)
  t773 = extract<63:56>(v7333)
  t774 = extract<55:48>(v7333)
  t775 = extract<47:40>(v7333)
  t776 = extract<39:32>(v7333)
  t777 = extract<31:24>(v7333)
  t778 = extract<23:16>(v7333)
  t779 = extract<15:8>(v7333)
  t780 = extract<31:0>(v7470)
  t781 = ((((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6804))
  t782 = zext<?>(v7482)
  t783 = extract<63:56>(v7484)
  t784 = extract<55:48>(v7484)
  t785 = extract<47:40>(v7484)
  t786 = extract<39:32>(v7484)
  t787 = extract<31:24>(v7483)
  t788 = extract<23:16>(v7483)
  t789 = extract<15:8>(v7483)
  t790 = (v7501 - v7508)
  t791 = extract<31:0>(v7525)
  t792 = extract<63:56>(v7577)
  t793 = extract<55:48>(v7577)
  t794 = extract<47:40>(v7577)
  t795 = extract<39:32>(v7577)
  t796 = extract<31:24>(v7577)
  t797 = extract<23:16>(v7577)
  t798 = extract<15:8>(v7577)
  t799 = (v7605 - v7612)
  t800 = (v7682 - v7689)
  t801 = extract<31:0>(v7629)
  t802 = (extract<31:0>(v7629) & extract<31:0>(v7706))
  t803 = extract<31:24>(v7718)
  t804 = extract<23:16>(v7718)
  t805 = extract<15:8>(v7718)
  t806 = extract<7:0>(v7718)
  t807 = extract<31:0>(v7706)
  t808 = (v7733 & extract<31:0>(v7470))
  t809 = (((v7627 == 1) ? 0x1 : 0x0) & ((v7523 == 1) ? 0x1 : 0x0))
  t810 = zext<?>(v7782)
  t811 = (v7736 & v7783)
  t812 = extract<63:56>(v7805)
  t813 = extract<55:48>(v7805)
  t814 = extract<47:40>(v7805)
  t815 = extract<39:32>(v7805)
  t816 = extract<31:24>(v7805)
  t817 = extract<23:16>(v7805)
  t818 = extract<15:8>(v7805)
  t819 = extract<63:56>(v7921)
  t820 = extract<55:48>(v7921)
  t821 = extract<47:40>(v7921)
  t822 = extract<39:32>(v7921)
  t823 = extract<31:24>(v7921)
  t824 = extract<23:16>(v7921)
  t825 = extract<15:8>(v7921)
  t826 = extract<63:56>(v7929)
  t827 = extract<55:48>(v7929)
  t828 = extract<47:40>(v7929)
  t829 = extract<39:32>(v7929)
  t830 = extract<31:24>(v7929)
  t831 = extract<23:16>(v7929)
  t832 = extract<15:8>(v7929)
  t833 = extract<63:56>(v7986)
  t834 = extract<55:48>(v7986)
  t835 = extract<47:40>(v7986)
  t836 = extract<39:32>(v7986)
  t837 = extract<31:24>(v7986)
  t838 = extract<23:16>(v7986)
  t839 = extract<15:8>(v7986)
  t840 = extract<63:56>(v7975)
  t841 = extract<55:48>(v7975)
  t842 = extract<47:40>(v7975)
  t843 = extract<39:32>(v7975)
  t844 = extract<31:24>(v7975)
  t845 = extract<23:16>(v7975)
  t846 = extract<15:8>(v7975)
  t847 = extract<63:56>(v8052)
  t848 = extract<55:48>(v8052)
  t849 = extract<47:40>(v8052)
  t850 = extract<39:32>(v8052)
  t851 = extract<31:24>(v8052)
  t852 = extract<23:16>(v8052)
  t853 = extract<15:8>(v8052)
  t854 = extract<31:0>(v7944)
  t855 = ((extract<7:0>(v7944) ^ 0xbd) + 0xc3)
  t856 = zext<?>(v8098)
  t857 = extract<63:56>(v8411)
  t858 = extract<55:48>(v8411)
  t859 = extract<47:40>(v8411)
  t860 = extract<39:32>(v8411)
  t861 = extract<31:24>(v8411)
  t862 = extract<23:16>(v8411)
  t863 = extract<15:8>(v8411)
  t864 = extract<63:56>(v8426)
  t865 = extract<55:48>(v8426)
  t866 = extract<47:40>(v8426)
  t867 = extract<39:32>(v8426)
  t868 = extract<31:24>(v8426)
  t869 = extract<23:16>(v8426)
  t870 = extract<15:8>(v8426)
  t871 = extract<63:56>(v8447)
  t872 = extract<55:48>(v8447)
  t873 = extract<47:40>(v8447)
  t874 = extract<39:32>(v8447)
  t875 = extract<31:24>(v8447)
  t876 = extract<23:16>(v8447)
  t877 = extract<15:8>(v8447)
  t878 = extract<63:56>(v8470)
  t879 = extract<55:48>(v8470)
  t880 = extract<47:40>(v8470)
  t881 = extract<39:32>(v8470)
  t882 = extract<31:24>(v8470)
  t883 = extract<23:16>(v8470)
  t884 = extract<15:8>(v8470)
  t885 = extract<63:56>(v8538)
  t886 = extract<55:48>(v8538)
  t887 = extract<47:40>(v8538)
  t888 = extract<39:32>(v8538)
  t889 = extract<31:24>(v8538)
  t890 = extract<23:16>(v8538)
  t891 = extract<15:8>(v8538)
  t892 = (((v6130 == 1) ? 0x1 : 0x0) & ((v5944 == 1) ? 0x1 : 0x0))
  t893 = zext<?>(v8602)
  t894 = (v8606 & v8603)
  t895 = extract<63:56>(v8619)
  t896 = extract<55:48>(v8619)
  t897 = extract<47:40>(v8619)
  t898 = extract<39:32>(v8619)
  t899 = extract<31:24>(v8619)
  t900 = extract<23:16>(v8619)
  t901 = extract<15:8>(v8619)
  t902 = extract<31:0>(v8656)
  t903 = (v8686 - extract<31:0>(v8678))
  t904 = (v8689 * v8609)
  t905 = (v8698 + extract<31:0>(v8678))
  t906 = extract<63:56>(v8704)
  t907 = extract<55:48>(v8704)
  t908 = extract<47:40>(v8704)
  t909 = extract<39:32>(v8704)
  t910 = extract<31:24>(v8703)
  t911 = extract<23:16>(v8703)
  t912 = extract<15:8>(v8703)
  t913 = (extract<31:0>(v8730) - extract<31:0>(v8723))
  t914 = (v8737 * v8609)
  t915 = (v8746 + extract<31:0>(v8723))
  t916 = extract<63:56>(v8752)
  t917 = extract<55:48>(v8752)
  t918 = extract<47:40>(v8752)
  t919 = extract<39:32>(v8752)
  t920 = extract<31:24>(v8751)
  t921 = extract<23:16>(v8751)
  t922 = extract<15:8>(v8751)
  t923 = extract<31:0>(v8668)
  t924 = (v8771 - v8703)
  t925 = (extract<31:0>(v8789) - v8751)
  t926 = (0x32b59173 - extract<31:0>(v8564))
  t927 = (v8853 * v8609)
  t928 = (v8867 & 0x1)
  t929 = extract<31:24>(v8870)
  t930 = extract<23:16>(v8870)
  t931 = extract<15:8>(v8870)
  t932 = extract<7:0>(v8870)
  t933 = (v8827 & v8870)
  t934 = (v8862 + extract<31:0>(v8564))
  t935 = -(v8893)
  t936 = (v8906 * v8885)
  t937 = (v8915 + v8893)
  t938 = (0x745ee063 - extract<31:0>(v8931))
  t939 = (v8945 * v8609)
  t940 = (v8954 + extract<31:0>(v8931))
  t941 = -(v8959)
  t942 = (v8977 * v8885)
  t943 = (v8986 + v8959)
  t944 = extract<31:0>(v9013)
  t945 = (v9059 - v8703)
  t946 = (v9064 * v8885)
  t947 = extract<31:24>(v9094)
  t948 = extract<23:16>(v9094)
  t949 = extract<15:8>(v9094)
  t950 = extract<7:0>(v9094)
  t951 = (extract<31:0>(v9106) - v8751)
  t952 = (v9115 * v8885)
  t953 = extract<31:24>(v8922)
  t954 = extract<23:16>(v8922)
  t955 = extract<15:8>(v8922)
  t956 = extract<7:0>(v8922)
  t957 = (0x811e9b4f - v8922)
  t958 = (0x131416d9 - v8991)
  t959 = extract<63:56>(v9000)
  t960 = extract<55:48>(v9000)
  t961 = extract<47:40>(v9000)
  t962 = extract<39:32>(v9000)
  t963 = extract<31:24>(v8991)
  t964 = extract<23:16>(v8991)
  t965 = extract<15:8>(v8991)
  t966 = extract<31:0>(v9033)
  t967 = (v9224 - v8703)
  t968 = (v9227 - v9094)
  t969 = (extract<31:0>(v9259) - v8751)
  t970 = (v9266 - v9145)
  t971 = extract<63:56>((v8538 + v9304))
  t972 = extract<55:48>((v8538 + v9304))
  t973 = extract<47:40>((v8538 + v9304))
  t974 = extract<39:32>((v8538 + v9304))
  t975 = extract<31:24>((v8538 + v9304))
  t976 = extract<23:16>((v8538 + v9304))
  t977 = extract<15:8>((v8538 + v9304))
  t978 = (0x8aa86a3a - v8922)
  t979 = (v9325 * v7192)
  t980 = extract<63:56>(v9345)
  t981 = extract<55:48>(v9345)
  t982 = extract<47:40>(v9345)
  t983 = extract<39:32>(v9345)
  t984 = extract<31:24>(v9344)
  t985 = extract<23:16>(v9344)
  t986 = extract<15:8>(v9344)
  t987 = (0x7a4613ab - v8991)
  t988 = (v9360 * v7192)
  t989 = extract<63:56>(v9378)
  t990 = extract<55:48>(v9378)
  t991 = extract<47:40>(v9378)
  t992 = extract<39:32>(v9378)
  t993 = extract<31:24>(v9377)
  t994 = extract<23:16>(v9377)
  t995 = extract<15:8>(v9377)
  t996 = extract<31:0>(v9051)
  t997 = (v9393 - v8703)
  t998 = (v9396 - v9094)
  t999 = (v9413 * v7192)
  t1000 = (extract<31:0>(v9437) - v8751)
  t1001 = (v9444 - v9145)
  t1002 = (v9461 * v7192)
  t1003 = extract<63:56>((v5421 | v9342))
  t1004 = extract<55:48>((v5421 | v9342))
  t1005 = extract<47:40>((v5421 | v9342))
  t1006 = extract<39:32>((v5421 | v9342))
  t1007 = extract<31:24>((v5421 | v9342))
  t1008 = extract<23:16>((v5421 | v9342))
  t1009 = extract<15:8>((v5421 | v9342))
  t1010 = extract<63:56>(v9548)
  t1011 = extract<55:48>(v9548)
  t1012 = extract<47:40>(v9548)
  t1013 = extract<39:32>(v9548)
  t1014 = extract<31:24>(v9548)
  t1015 = extract<23:16>(v9548)
  t1016 = extract<15:8>(v9548)
  t1017 = extract<63:56>(v9585)
  t1018 = extract<55:48>(v9585)
  t1019 = extract<47:40>(v9585)
  t1020 = extract<39:32>(v9585)
  t1021 = extract<31:24>(v9585)
  t1022 = extract<23:16>(v9585)
  t1023 = extract<15:8>(v9585)
  t1024 = extract<63:56>(v9604)
  t1025 = extract<55:48>(v9604)
  t1026 = extract<47:40>(v9604)
  t1027 = extract<39:32>(v9604)
  t1028 = extract<31:24>(v9604)
  t1029 = extract<23:16>(v9604)
  t1030 = extract<15:8>(v9604)
  t1031 = (v8870 & extract<31:0>(v9617))
  t1032 = (v9629 & extract<31:0>(v9617))
  t1033 = (v9632 & v7718)
  t1034 = extract<31:24>(v9640)
  t1035 = extract<23:16>(v9640)
  t1036 = extract<15:8>(v9640)
  t1037 = extract<31:0>(v9685)
  t1038 = (v9693 - v8991)
  t1039 = (v9698 - v9377)
  t1040 = (v9719 * v9621)
  t1041 = extract<31:24>(v9621)
  t1042 = extract<23:16>(v9621)
  t1043 = extract<15:8>(v9621)
  t1044 = extract<7:0>(v9621)
  t1045 = extract<31:0>(v9667)
  t1046 = (v9740 - v8991)
  t1047 = (v9743 - v9377)
  t1048 = (v9760 - v9728)
  t1049 = (v9769 * v9640)
  t1050 = (extract<31:0>(v9783) - v8703)
  t1051 = (v9792 - v9094)
  t1052 = (v9813 - v9430)
  t1053 = (v9830 * v9621)
  t1054 = (extract<31:0>(v9844) - v8703)
  t1055 = (v9851 - v9094)
  t1056 = (v9868 - v9430)
  t1057 = (v9885 - v9839)
  t1058 = (v9894 * v9640)
  t1059 = (v9640 | v9621)
  t1060 = (extract<31:0>(v9918) ^ 0xc06b90ee)
  t1061 = (v9920 - v8922)
  t1062 = (v9930 - v9344)
  t1063 = (v9949 + 0xc2a1c372)
  t1064 = (v9958 * v9910)
  t1065 = (v8922 + v9344)
  t1066 = (v9980 + v9967)
  t1067 = extract<31:24>(v9989)
  t1068 = extract<23:16>(v9989)
  t1069 = extract<15:8>(v9989)
  t1070 = (v8991 + v9377)
  t1071 = (v10017 + v9728)
  t1072 = (v10026 + v9778)
  t1073 = extract<31:24>(v10035)
  t1074 = extract<23:16>(v10035)
  t1075 = extract<15:8>(v10035)
  t1076 = extract<7:0>(v10035)
  t1077 = (v8703 + v9094)
  t1078 = (v10063 + v9430)
  t1079 = (v10080 + v9839)
  t1080 = (v9905 + v10089)
  t1081 = extract<31:24>(v10098)
  t1082 = extract<23:16>(v10098)
  t1083 = extract<15:8>(v10098)
  t1084 = (v8751 + v9145)
  t1085 = (v9478 + v10126)
  t1086 = extract<31:24>(v10143)
  t1087 = extract<23:16>(v10143)
  t1088 = extract<15:8>(v10143)
  t1089 = extract<7:0>(v10143)
  t1090 = extract<63:56>(v10171)
  t1091 = extract<55:48>(v10171)
  t1092 = extract<47:40>(v10171)
  t1093 = extract<39:32>(v10171)
  t1094 = extract<31:24>(v10171)
  t1095 = extract<23:16>(v10171)
  t1096 = extract<15:8>(v10171)
  t1097 = ~(extract<7:0>(v10192))
  t1098 = zext<?>(v10196)
  t1099 = (v10197 & 0x1)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410e3b54: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1401d53da: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1401d53ec: mov rsi, rdx
    rsi = v2795;

    // 0x1401d53ef: xor rsi, rax
    rsi = t1;

    // 0x1401d53f2: imul rsi, rax
    rsi = t2;

    // 0x1401d53f6: mov rcx, rsi
    rcx = v2808;

    // 0x1401d53f9: shr rcx, 0x3c
    rcx = t3;

    // 0x1401d53fd: mov rdi, rsi
    rdi = v2808;

    // 0x1401d5400: shr rdi, 0x20
    rdi = t4;

    // 0x1401d5404: shr rdi, cl
    rdi = t5;

    // 0x1401d5407: xor rdi, rsi
    rdi = t6;

    // 0x1401d540a: imul rdi, rax
    rdi = t7;

    // 0x1401d5418: mov rsi, rdx
    rsi = v2795;

    // 0x1401d541b: xor rsi, rax
    rsi = t8;

    // 0x1401d541e: imul rsi, rax
    rsi = t9;

    // 0x1401d5422: mov rcx, rsi
    rcx = v2859;

    // 0x1401d5425: shr rcx, 0x3c
    rcx = t10;

    // 0x1401d5429: mov r9, rsi
    r9 = v2859;

    // 0x1401d542c: shr r9, 0x20
    r9 = t11;

    // 0x1401d5430: shr r9, cl
    r9 = t12;

    // 0x1401d5433: xor r9, rsi
    r9 = t13;

    // 0x1401d5436: imul r9, rax
    r9 = t14;

    // 0x1401d543a: xor r9, rdi
    r9 = t15;

    // 0x1401d5447: add r8, r9
    r8 = t16;

    // 0x1401d5454: mov rsi, rdx
    rsi = v2795;

    // 0x1401d5457: xor rsi, rax
    rsi = t17;

    // 0x1401d545a: imul rsi, rax
    rsi = t18;

    // 0x1401d545e: mov rcx, rsi
    rcx = v2927;

    // 0x1401d5461: shr rcx, 0x3c
    rcx = t19;

    // 0x1401d5465: mov r9, rsi
    r9 = v2927;

    // 0x1401d5468: shr r9, 0x20
    r9 = t20;

    // 0x1401d546c: shr r9, cl
    r9 = t21;

    // 0x1401d546f: xor r9, rsi
    r9 = t22;

    // 0x1401d5472: imul r9, rax
    r9 = t23;

    // 0x1401d5476: xor r9, rdi
    r9 = t24;

    // 0x1401d548d: mov r10, rdx
    r10 = v2795;

    // 0x1401d5490: xor r10, rsi
    r10 = t25;

    // 0x1401d5493: imul r10, rsi
    r10 = t26;

    // 0x1401d5497: mov rcx, r10
    rcx = v2987;

    // 0x1401d549a: shr rcx, 0x3c
    rcx = t27;

    // 0x1401d549e: mov r11, r10
    r11 = v2987;

    // 0x1401d54a1: shr r11, 0x20
    r11 = t28;

    // 0x1401d54a5: shr r11, cl
    r11 = t29;

    // 0x1401d54a8: xor rax, r9
    rax = t30;

    // 0x1401d54ab: xor r11, r10
    r11 = t31;

    // 0x1401d54ae: imul r11, rsi
    r11 = t32;

    // 0x1401d54b2: xor r11, rdi
    r11 = t33;

    // 0x1401d54bf: xor rcx, r11
    rcx = t34;

    // 0x1401d54c4: or rcx, rax
    rcx = t35;

    // 0x1401d54c7: sete bl
    rbx = t36;

    // 0x1401d54d4: xor rdx, r9
    rdx = t37;

    // 0x1401d54d7: imul rdx, r9
    rdx = t38;

    // 0x1401d54db: mov rcx, rdx
    rcx = v3075;

    // 0x1401d54de: shr rcx, 0x3c
    rcx = t39;

    // 0x1401d54e2: mov r10, rdx
    r10 = v3075;

    // 0x1401d54e5: shr r10, 0x20
    r10 = t40;

    // 0x1401d54e9: shr r10, cl
    r10 = t41;

    // 0x1401d54ec: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1401d54f1: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2744;

    // 0x1401d54f9: xor r10, rdx
    r10 = t42;

    // 0x1401d54fc: imul r10, r9
    r10 = t43;

    // 0x1401d5500: xor r10, rdi
    r10 = t44;

    // 0x1401d5512: sete dil
    rdi = t45;

    // 0x1401d5516: and edi, ebx
    rdi = t46;

    // 0x1401d5518: imul rdi, r8
    rdi = t47;

    // 0x1401d551c: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1401d5520: add rdx, rdi
    rdx = t48;

    // 0x1401d5547: sub r9, rdi
    r9 = t49;

    // 0x1401d5558: mov r14, rsi
    r14 = v3104;

    // 0x1401d555b: xor r14, r11
    r14 = t50;

    // 0x1401d555e: imul r14, r11
    r14 = t51;

    // 0x1401d5562: mov rcx, r14
    rcx = v3222;

    // 0x1401d5565: shr rcx, 0x3c
    rcx = t52;

    // 0x1401d5569: mov r10, r14
    r10 = v3222;

    // 0x1401d556c: shr r10, 0x20
    r10 = t53;

    // 0x1401d5570: shr r10, cl
    r10 = t54;

    // 0x1401d557d: mov r13, rsi
    r13 = v3104;

    // 0x1401d5580: xor r13, r15
    r13 = t55;

    // 0x1401d5583: imul r13, r15
    r13 = t56;

    // 0x1401d5587: mov rcx, r13
    rcx = v3262;

    // 0x1401d558a: shr rcx, 0x3c
    rcx = t57;

    // 0x1401d558e: mov rbp, r13
    rbp = v3262;

    // 0x1401d5591: shr rbp, 0x20
    rbp = t58;

    // 0x1401d5595: shr rbp, cl
    rbp = t59;

    // 0x1401d5598: xor r10, r14
    r10 = t60;

    // 0x1401d559b: imul r10, r11
    r10 = t61;

    // 0x1401d559f: xor rbp, r13
    rbp = t62;

    // 0x1401d55a2: imul rbp, r15
    rbp = t63;

    // 0x1401d55a6: xor rbp, r10
    rbp = t64;

    // 0x1401d55b3: xor r11, rbp
    r11 = t65;

    // 0x1401d55c0: mov r15, rsi
    r15 = v3104;

    // 0x1401d55c3: xor r15, r14
    r15 = t66;

    // 0x1401d55c6: imul r15, r14
    r15 = t67;

    // 0x1401d55ca: mov rcx, r15
    rcx = v3340;

    // 0x1401d55cd: shr rcx, 0x3c
    rcx = t68;

    // 0x1401d55d1: mov r13, r15
    r13 = v3340;

    // 0x1401d55d4: shr r13, 0x20
    r13 = t69;

    // 0x1401d55d8: shr r13, cl
    r13 = t70;

    // 0x1401d55db: xor r13, r15
    r13 = t71;

    // 0x1401d55de: imul r13, r14
    r13 = t72;

    // 0x1401d55e2: xor r13, r10
    r13 = t73;

    // 0x1401d55ef: xor rcx, r13
    rcx = t74;

    // 0x1401d55f2: or rcx, r11
    rcx = t75;

    // 0x1401d55f5: sete cl
    rcx = t76;

    // 0x1401d5604: mov r14, rsi
    r14 = v3104;

    // 0x1401d5607: xor r14, r11
    r14 = t77;

    // 0x1401d560a: imul r14, r11
    r14 = t78;

    // 0x1401d560e: mov rcx, r14
    rcx = v3423;

    // 0x1401d5611: shr rcx, 0x3c
    rcx = t79;

    // 0x1401d5615: mov r15, r14
    r15 = v3423;

    // 0x1401d5618: shr r15, 0x20
    r15 = t80;

    // 0x1401d561c: shr r15, cl
    r15 = t81;

    // 0x1401d561f: xor r15, r14
    r15 = t82;

    // 0x1401d5622: imul r15, r11
    r15 = t83;

    // 0x1401d5626: xor r15, r10
    r15 = t84;

    // 0x1401d5639: sete r11b
    r11 = t85;

    // 0x1401d564d: xor rsi, rbx
    rsi = t86;

    // 0x1401d5650: imul rsi, rbx
    rsi = t87;

    // 0x1401d5654: mov rcx, rsi
    rcx = v3507;

    // 0x1401d5657: shr rcx, 0x3c
    rcx = t88;

    // 0x1401d565b: mov r14, rsi
    r14 = v3507;

    // 0x1401d565e: shr r14, 0x20
    r14 = t89;

    // 0x1401d5662: shr r14, cl
    r14 = t90;

    // 0x1401d5665: xor r14, rsi
    r14 = t91;

    // 0x1401d5668: imul r14, rbx
    r14 = t92;

    // 0x1401d566c: xor r14, r10
    r14 = t93;

    // 0x1401d566f: sub r14, rdi
    r14 = t94;

    // 0x1401d5672: sub r14, r9
    r14 = v3554;

    // 0x1401d567f: add rsi, r14
    rsi = t95;

    // 0x1401d5682: add r9, rdx
    r9 = v3159;

    // 0x1401d568f: add rcx, r9
    rcx = t96;

    // 0x1401d5696: add rcx, rsi
    rcx = v3590;

    // 0x1401d5699: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1401d56a1: or r11, r8
    r11 = v3195;

    // 0x1401d56a4: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x1401d56ac: sub rdi, rsi
    rdi = t97;

    // 0x1401d56b3: add rdi, rsi
    rdi = v3610;

    // 0x1401d56b6: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1401d56f9: add rax, rdx
    rax = t98;

    // 0x1401d5712: add rax, rsi
    rax = v3641;

    // 0x1401d5722: add rdx, rcx
    rdx = t99;

    // 0x1401d5725: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v3676;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v3705;

    // 0x14038d534: mov rsp, r12
    rsp = v2673;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t100;
    zmm0 = t101;
    zmm0 = t102;
    zmm0 = t103;
    zmm0 = t104;
    zmm0 = t105;
    zmm0 = t106;
    zmm0 = t107;
    zmm0 = t108;
    zmm0 = t109;
    zmm0 = 0xffffffffffffffd00000000000000000;

    // 0x14038d56b: mov r12, rsp
    r12 = v3778;

    // 0x140185b4c: mov rax, qword ptr [r12]
    rax = v3602;

    // 0x140185b5a: add rcx, rax
    rcx = t110;

    // 0x140185b8f: add rdx, rax
    rdx = t111;

    // 0x140185b9a: add rcx, qword ptr [r12 + 0xc0]
    rcx = t112;

    // 0x140185bac: add rax, rcx
    rax = t113;

    // 0x14057e97f: mov rbp, rsp
    rbp = v4900;

    // 0x14057e9ac: mov rax, qword ptr [r12 + 0x1a8]
    rax = v4861;

    // 0x14057e9be: xor r13, rax
    r13 = t114;

    // 0x14057e9df: mov r9, rsi
    r9 = v4978;

    // 0x14057e9e9: mov rcx, r9
    rcx = v4996;

    // 0x14057e9f0: mov r10, r9
    r10 = v4996;

    // 0x14057ea0b: mov r14, r10
    r14 = v5042;

    // 0x14057ea18: mov r9, rsi
    r9 = v4978;

    // 0x14057ea1b: mov rbx, rsi
    rbx = v4978;

    // 0x14057ea25: mov rcx, r9
    rcx = v5061;

    // 0x14057ea2c: mov r10, r9
    r10 = v5061;

    // 0x14057ea36: sub rdi, r13
    rdi = t115;

    // 0x14057ea43: mov r15, r14
    r15 = v5046;

    // 0x14057ea66: mov r9, rbx
    r9 = v5052;

    // 0x14057ea69: mov r14, rbx
    r14 = v5052;

    // 0x14057ea77: mov rcx, r9
    rcx = v5168;

    // 0x14057ea7e: mov r10, r9
    r10 = v5168;

    // 0x14057eab5: mov r9, r14
    r9 = v5148;

    // 0x14057eabf: mov rcx, r9
    rcx = v5263;

    // 0x14057eac6: mov r10, r9
    r10 = v5263;

    // 0x14057eb12: seta sil
    rsi = t116;

    // 0x14057eb25: seta bl
    rbx = t117;

    // 0x14057eb38: mov r8, rax
    r8 = v4950;

    // 0x14057eb40: setb cl
    rcx = t118;

    // 0x14057eb4a: or rcx, rsi
    rcx = t119;

    // 0x14057eb57: sub rdx, r13
    rdx = t120;

    // 0x14057eb5a: sub rdx, rdi
    rdx = v5451;

    // 0x14057eb5d: imul rdx, rcx
    rdx = t121;

    // 0x14057eb61: add r13, r11
    r13 = t122;

    // 0x14057eb64: add r13, rdi
    r13 = v5471;

    // 0x14057eb67: add r13, rdx
    r13 = t123;

    // 0x14057eb74: xor rcx, rax
    rcx = t124;

    // 0x14057eb77: mov rdi, r11
    rdi = v4922;

    // 0x14057eb81: add rdi, rcx
    rdi = t125;

    // 0x14057eb8e: add rax, rdi
    rax = t126;

    // 0x14057eba3: xor rcx, r8
    rcx = t127;

    // 0x14057ebb3: add rax, rcx
    rax = t128;

    // 0x14057ebc7: xor rcx, r8
    rcx = t129;

    // 0x14057ebd4: add rdx, rcx
    rdx = t130;

    // 0x14057ebe5: xor rcx, r8
    rcx = t131;

    // 0x14057ebfa: add r11, rcx
    r11 = t132;

    // 0x14057ebfd: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14057ec0c: mov r14, rcx
    r14 = v5671;

    // 0x14057ec0f: mov r8, rcx
    r8 = v5671;

    // 0x14057ec12: xor r14, rbx
    r14 = t133;

    // 0x14057ec15: imul r14, rbx
    r14 = t134;

    // 0x14057ec19: mov rcx, r14
    rcx = v5686;

    // 0x14057ec1c: shr rcx, 0x3c
    rcx = t135;

    // 0x14057ec20: mov r10, r14
    r10 = v5686;

    // 0x14057ec23: shr r10, 0x20
    r10 = t136;

    // 0x14057ec27: shr r10, cl
    r10 = t137;

    // 0x14057ec34: add rcx, r11
    rcx = t138;

    // 0x14057ec37: mov rdx, rcx
    rdx = v5717;

    // 0x14057ec3a: xor r10, r14
    r10 = t139;

    // 0x14057ec3d: imul r10, rbx
    r10 = t140;

    // 0x14057ec4b: mov rbx, r8
    rbx = v5677;

    // 0x14057ec4e: xor rbx, r11
    rbx = t141;

    // 0x14057ec51: imul rbx, r11
    rbx = t142;

    // 0x14057ec55: mov rcx, rbx
    rcx = v5749;

    // 0x14057ec58: shr rcx, 0x3c
    rcx = t143;

    // 0x14057ec5c: mov rdi, rbx
    rdi = v5749;

    // 0x14057ec5f: shr rdi, 0x20
    rdi = t144;

    // 0x14057ec63: shr rdi, cl
    rdi = t145;

    // 0x14057ec70: mov r15, r8
    r15 = v5677;

    // 0x14057ec73: xor r15, r14
    r15 = t146;

    // 0x14057ec76: imul r15, r14
    r15 = t147;

    // 0x14057ec7a: mov rcx, r15
    rcx = v5789;

    // 0x14057ec7d: shr rcx, 0x3c
    rcx = t148;

    // 0x14057ec81: mov r9, r12
    r9 = v4791;

    // 0x14057ec84: mov r12, r15
    r12 = v5789;

    // 0x14057ec87: shr r12, 0x20
    r12 = t149;

    // 0x14057ec8b: shr r12, cl
    r12 = t150;

    // 0x14057ec8e: xor rdi, rbx
    rdi = t151;

    // 0x14057ec91: imul rdi, r11
    rdi = t152;

    // 0x14057ec95: xor r12, r15
    r12 = t153;

    // 0x14057ec98: imul r12, r14
    r12 = t154;

    // 0x14057eca3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5535;

    // 0x14057eca7: imul rcx, rsi
    rcx = t155;

    // 0x14057ecaf: mov rbx, rax
    rbx = v5584;

    // 0x14057ecb9: sub rbx, rax
    rbx = t156;

    // 0x14057ecbc: imul rbx, rsi
    rbx = t157;

    // 0x14057ecc0: imul rdx, rsi
    rdx = t158;

    // 0x14057ecc8: xor rdi, r10
    rdi = t159;

    // 0x14057ecd9: add r11, rdi
    r11 = t160;

    // 0x14057ecdc: xor r12, r10
    r12 = t161;

    // 0x14057ecec: sete sil
    rsi = t162;

    // 0x14057ed05: mov r15, r8
    r15 = v5677;

    // 0x14057ed08: xor r15, r14
    r15 = t163;

    // 0x14057ed0b: imul r15, r14
    r15 = t164;

    // 0x14057ed0f: mov rcx, r15
    rcx = v5974;

    // 0x14057ed12: shr rcx, 0x3c
    rcx = t165;

    // 0x14057ed16: mov r12, r15
    r12 = v5974;

    // 0x14057ed19: shr r12, 0x20
    r12 = t166;

    // 0x14057ed1d: shr r12, cl
    r12 = t167;

    // 0x14057ed20: xor r12, r15
    r12 = t168;

    // 0x14057ed23: imul r12, r14
    r12 = t169;

    // 0x14057ed27: xor r12, r10
    r12 = t170;

    // 0x14057ed39: sete al
    rax = t171;

    // 0x14057ed49: mov r15, r8
    r15 = v5677;

    // 0x14057ed4c: xor r15, r14
    r15 = t172;

    // 0x14057ed4f: imul r15, r14
    r15 = t173;

    // 0x14057ed53: mov rcx, r15
    rcx = v6058;

    // 0x14057ed56: shr rcx, 0x3c
    rcx = t174;

    // 0x14057ed5a: mov r12, r15
    r12 = v6058;

    // 0x14057ed5d: shr r12, 0x20
    r12 = t175;

    // 0x14057ed61: shr r12, cl
    r12 = t176;

    // 0x14057ed64: xor r12, r15
    r12 = t177;

    // 0x14057ed67: imul r12, r14
    r12 = t178;

    // 0x14057ed6b: xor r12, r10
    r12 = t179;

    // 0x14057ed6e: mov r15d, eax
    r15 = t180;

    // 0x14057ed71: and r15b, sil
    r15 = t181;

    // 0x14057ed83: sete al
    rax = t182;

    // 0x14057ed86: mov esi, eax
    rsi = t183;

    // 0x14057ed8e: mov rdx, qword ptr [r9 + 0x1a0]
    rdx = v4846;

    // 0x14057ed9f: mov r14, rdx
    r14 = v6144;

    // 0x14057eda9: mov rcx, r14
    rcx = v6157;

    // 0x14057edb0: mov rax, r14
    rax = v6157;

    // 0x14057edc7: mov rdi, rdx
    rdi = v6144;

    // 0x14057edd1: mov rcx, rdi
    rcx = v6204;

    // 0x14057edd8: mov r10, rdi
    r10 = v6204;

    // 0x14057eded: movzx ecx, r15b
    rcx = t184;

    // 0x14057edf1: and ecx, esi
    rcx = t185;

    // 0x14057edfa: imul r11, rcx
    r11 = t186;

    // 0x14057ee27: mov r10, rdx
    r10 = v6144;

    // 0x14057ee31: mov rcx, r10
    rcx = v6321;

    // 0x14057ee38: mov r14, r10
    r14 = v6321;

    // 0x14057ee60: mov rcx, qword ptr [r9]
    rcx = v4814;

    // 0x14057ee67: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x14057ee80: mov r14, qword ptr [r9 + 0x120]
    r14 = v3633;

    // 0x14057ee8e: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x14057eeae: sete r8b
    r8 = t187;

    // 0x14057eec0: mov r9, rdx
    r9 = v6144;

    // 0x14057eeca: mov rdi, rdx
    rdi = v6144;

    // 0x14057eed4: mov rcx, rdi
    rcx = v6499;

    // 0x14057eedb: mov r10, rdi
    r10 = v6499;

    // 0x14057eeec: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5855;

    // 0x14057eef4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5614;

    // 0x14057ef03: mov edx, r8d
    rdx = t188;

    // 0x14057ef06: and dl, r15b
    rdx = t189;

    // 0x14057ef31: mov rdi, r9
    rdi = v6477;

    // 0x14057ef3b: mov rcx, rdi
    rcx = v6623;

    // 0x14057ef42: mov r9, rdi
    r9 = v6623;

    // 0x14057ef5d: mov rcx, r9
    rcx = v6663;

    // 0x14057ef60: sub rcx, r11
    rcx = t190;

    // 0x14057ef6d: add r8, rcx
    r8 = t191;

    // 0x14057ef83: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5052;

    // 0x14057ef8e: mov rcx, rsi
    rcx = v6732;

    // 0x14057ef95: mov rdi, rsi
    rdi = v6732;

    // 0x14057efa3: add r8, r11
    r8 = v6271;

    // 0x14057efb1: mov rcx, rdi
    rcx = v6784;

    // 0x14057efbb: mov r12, qword ptr [rbp - 0x80]
    r12 = v5417;

    // 0x14057efbf: mov eax, r12d
    rax = t192;

    // 0x14057efc2: mov r14d, dword ptr [rbp - 8]
    r14 = t193;

    // 0x14057efc6: and eax, r14d
    rax = t194;

    // 0x14057efda: sub r15, r8
    r15 = t195;

    // 0x14057efdd: imul r15, rax
    r15 = t196;

    // 0x14057efe1: sub rcx, r8
    rcx = t197;

    // 0x14057efe4: sub rcx, r15
    rcx = t198;

    // 0x14057eff1: add rax, rcx
    rax = t199;

    // 0x14057eff4: mov r13, rax
    r13 = v6863;

    // 0x14057f001: mov rax, qword ptr [rbp - 0x20]
    rax = v6441;

    // 0x14057f005: mov r9, rax
    r9 = v6875;

    // 0x14057f008: xor r9, rsi
    r9 = t200;

    // 0x14057f00b: imul r9, rsi
    r9 = t201;

    // 0x14057f00f: mov rcx, r9
    rcx = v6886;

    // 0x14057f012: shr rcx, 0x3c
    rcx = t202;

    // 0x14057f016: mov rdx, r9
    rdx = v6886;

    // 0x14057f019: shr rdx, 0x20
    rdx = t203;

    // 0x14057f01d: shr rdx, cl
    rdx = t204;

    // 0x14057f02a: mov r10, rax
    r10 = v6875;

    // 0x14057f02d: xor r10, rdi
    r10 = t205;

    // 0x14057f030: imul r10, rdi
    r10 = t206;

    // 0x14057f034: mov rcx, r10
    rcx = v6926;

    // 0x14057f037: shr rcx, 0x3c
    rcx = t207;

    // 0x14057f03b: mov r11, r10
    r11 = v6926;

    // 0x14057f03e: shr r11, 0x20
    r11 = t208;

    // 0x14057f042: shr r11, cl
    r11 = t209;

    // 0x14057f045: xor rdx, r9
    rdx = t210;

    // 0x14057f048: imul rdx, rsi
    rdx = t211;

    // 0x14057f04c: xor r11, r10
    r11 = t212;

    // 0x14057f04f: imul r11, rdi
    r11 = t213;

    // 0x14057f053: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5340;

    // 0x14057f062: xor r11, rdx
    r11 = t214;

    // 0x14057f074: sete sil
    rsi = t215;

    // 0x14057f082: mov r9, rax
    r9 = v6875;

    // 0x14057f085: xor r9, rdi
    r9 = t216;

    // 0x14057f088: imul r9, rdi
    r9 = t217;

    // 0x14057f08c: mov rcx, r9
    rcx = v7038;

    // 0x14057f08f: shr rcx, 0x3c
    rcx = t218;

    // 0x14057f093: mov r10, r9
    r10 = v7038;

    // 0x14057f096: shr r10, 0x20
    r10 = t219;

    // 0x14057f09a: shr r10, cl
    r10 = t220;

    // 0x14057f09d: xor r10, r9
    r10 = t221;

    // 0x14057f0a0: imul r10, rdi
    r10 = t222;

    // 0x14057f0a4: and esi, r14d
    rsi = t223;

    // 0x14057f0a7: xor r10, rdx
    r10 = t224;

    // 0x14057f0b9: sete bl
    rbx = t225;

    // 0x14057f0c6: mov r9, rax
    r9 = v6875;

    // 0x14057f0c9: xor r9, rdi
    r9 = t226;

    // 0x14057f0cc: imul r9, rdi
    r9 = t227;

    // 0x14057f0d0: mov rcx, r9
    rcx = v7123;

    // 0x14057f0d3: shr rcx, 0x3c
    rcx = t228;

    // 0x14057f0d7: mov r10, r9
    r10 = v7123;

    // 0x14057f0da: shr r10, 0x20
    r10 = t229;

    // 0x14057f0de: shr r10, cl
    r10 = t230;

    // 0x14057f0e1: xor r10, r9
    r10 = t231;

    // 0x14057f0e4: imul r10, rdi
    r10 = t232;

    // 0x14057f0e8: xor r10, rdx
    r10 = t233;

    // 0x14057f0fd: sete cl
    rcx = t234;

    // 0x14057f100: and ecx, ebx
    rcx = t235;

    // 0x14057f102: and ecx, esi
    rcx = t236;

    // 0x14057f104: mov r9, rcx
    r9 = v7193;

    // 0x14057f115: mov rdi, rax
    rdi = v6875;

    // 0x14057f118: xor rdi, rsi
    rdi = t237;

    // 0x14057f11b: imul rdi, rsi
    rdi = t238;

    // 0x14057f11f: mov rcx, rdi
    rcx = v7224;

    // 0x14057f122: shr rcx, 0x3c
    rcx = t239;

    // 0x14057f126: mov rax, rdi
    rax = v7224;

    // 0x14057f129: shr rax, 0x20
    rax = t240;

    // 0x14057f12d: shr rax, cl
    rax = t241;

    // 0x14057f130: xor rax, rdi
    rax = t242;

    // 0x14057f133: imul rax, rsi
    rax = t243;

    // 0x14057f137: xor rax, rdx
    rax = t244;

    // 0x14057f141: mov rcx, rax
    rcx = v7264;

    // 0x14057f144: sub rcx, r8
    rcx = t245;

    // 0x14057f147: sub rcx, r15
    rcx = t246;

    // 0x14057f151: sub rcx, r13
    rcx = v7292;

    // 0x14057f15e: add rsi, rcx
    rsi = t247;

    // 0x14057f161: imul rsi, r9
    rsi = t248;

    // 0x14057f165: lea rax, [r15 + r13]
    rax = v6841;

    // 0x14057f170: lea rcx, [rax + r8]
    rcx = t249;

    // 0x14057f174: add rcx, rsi
    rcx = t250;

    // 0x14057f181: sub rbx, rcx
    rbx = t251;

    // 0x14057f18e: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5677;

    // 0x14057f195: mov rdi, r13
    rdi = v7368;

    // 0x14057f198: xor rdi, r9
    rdi = t252;

    // 0x14057f19b: imul rdi, r9
    rdi = t253;

    // 0x14057f19f: mov rcx, rdi
    rcx = v7379;

    // 0x14057f1a2: shr rcx, 0x3c
    rcx = t254;

    // 0x14057f1a6: mov rdx, rdi
    rdx = v7379;

    // 0x14057f1a9: shr rdx, 0x20
    rdx = t255;

    // 0x14057f1ad: shr rdx, cl
    rdx = t256;

    // 0x14057f1b0: xor rdx, rdi
    rdx = t257;

    // 0x14057f1bd: mov r10, r13
    r10 = v7368;

    // 0x14057f1c0: xor r10, rdi
    r10 = t258;

    // 0x14057f1c3: imul r10, rdi
    r10 = t259;

    // 0x14057f1c7: mov rcx, r10
    rcx = v7426;

    // 0x14057f1ca: shr rcx, 0x3c
    rcx = t260;

    // 0x14057f1ce: mov r11, r10
    r11 = v7426;

    // 0x14057f1d1: shr r11, 0x20
    r11 = t261;

    // 0x14057f1d5: shr r11, cl
    r11 = t262;

    // 0x14057f1d8: imul rdx, r9
    rdx = t263;

    // 0x14057f1dc: xor r11, r10
    r11 = t264;

    // 0x14057f1df: imul r11, rdi
    r11 = t265;

    // 0x14057f1e3: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5379;

    // 0x14057f1ea: mov ecx, r14d
    rcx = t266;

    // 0x14057f1ed: and cl, r12b
    rcx = t267;

    // 0x14057f1f0: movzx eax, cl
    rax = t268;

    // 0x14057f1fa: imul rbx, rax
    rbx = t269;

    // 0x14057f1fe: xor r11, rdx
    r11 = t270;

    // 0x14057f210: sete dil
    rdi = t271;

    // 0x14057f214: mov r11d, edi
    r11 = t272;

    // 0x14057f224: mov r9, r13
    r9 = v7368;

    // 0x14057f227: xor r9, rdi
    r9 = t273;

    // 0x14057f22a: imul r9, rdi
    r9 = t274;

    // 0x14057f22e: mov rcx, r9
    rcx = v7548;

    // 0x14057f231: shr rcx, 0x3c
    rcx = t275;

    // 0x14057f235: mov r10, r9
    r10 = v7548;

    // 0x14057f238: shr r10, 0x20
    r10 = t276;

    // 0x14057f23c: shr r10, cl
    r10 = t277;

    // 0x14057f23f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5584;

    // 0x14057f246: mov rax, qword ptr [rbp - 0x70]
    rax = v5886;

    // 0x14057f255: xor r10, r9
    r10 = t278;

    // 0x14057f258: imul r10, rdi
    r10 = t279;

    // 0x14057f25c: xor r10, rdx
    r10 = t280;

    // 0x14057f26e: sete dil
    rdi = t281;

    // 0x14057f27c: mov r9, r13
    r9 = v7368;

    // 0x14057f27f: xor r9, rax
    r9 = t282;

    // 0x14057f282: imul r9, rax
    r9 = t283;

    // 0x14057f286: mov rcx, r9
    rcx = v7642;

    // 0x14057f289: shr rcx, 0x3c
    rcx = t284;

    // 0x14057f28d: mov r10, r9
    r10 = v7642;

    // 0x14057f290: shr r10, 0x20
    r10 = t285;

    // 0x14057f294: shr r10, cl
    r10 = t286;

    // 0x14057f297: xor r10, r9
    r10 = t287;

    // 0x14057f29a: imul r10, rax
    r10 = t288;

    // 0x14057f29e: xor r10, rdx
    r10 = t289;

    // 0x14057f2b0: sete cl
    rcx = t290;

    // 0x14057f2b3: mov r12d, edi
    r12 = t291;

    // 0x14057f2b6: and r12b, r11b
    r12 = t292;

    // 0x14057f2b9: and edi, ecx
    rdi = t293;

    // 0x14057f2c1: mov r9d, ecx
    r9 = t294;

    // 0x14057f2c4: and r9d, r14d
    r9 = t295;

    // 0x14057f2d1: xor r13, rdi
    r13 = t296;

    // 0x14057f2d4: imul r13, rdi
    r13 = t297;

    // 0x14057f2d8: mov rcx, r13
    rcx = v7753;

    // 0x14057f2db: shr rcx, 0x3c
    rcx = t298;

    // 0x14057f2df: mov r10, r13
    r10 = v7753;

    // 0x14057f2e2: shr r10, 0x20
    r10 = t299;

    // 0x14057f2e6: shr r10, cl
    r10 = t300;

    // 0x14057f2e9: movzx ecx, r12b
    rcx = t301;

    // 0x14057f2ed: and r9d, ecx
    r9 = t302;

    // 0x14057f2f0: xor r10, r13
    r10 = t303;

    // 0x14057f2f3: imul r10, rdi
    r10 = t304;

    // 0x14057f2f7: xor r10, rdx
    r10 = t305;

    // 0x14057f301: mov rcx, r10
    rcx = v7805;

    // 0x14057f304: sub rcx, r8
    rcx = t306;

    // 0x14057f307: sub rcx, r15
    rcx = t307;

    // 0x14057f30a: sub rcx, qword ptr [rbp - 0x98]
    rcx = v7833;

    // 0x14057f311: sub rcx, rsi
    rcx = t308;

    // 0x14057f314: sub rcx, rbx
    rcx = t309;

    // 0x14057f321: add rdx, rcx
    rdx = t310;

    // 0x14057f324: add r8, qword ptr [rbp - 0x40]
    r8 = t311;

    // 0x14057f328: add r8, qword ptr [rbp - 0xa8]
    r8 = t312;

    // 0x14057f32f: add r8, rsi
    r8 = t313;

    // 0x14057f332: add r8, rbx
    r8 = t314;

    // 0x14057f33f: add rax, r8
    rax = t315;

    // 0x14057f342: imul rdx, r9
    rdx = t316;

    // 0x14057f346: add rax, rdx
    rax = t317;

    // 0x14057f349: mov rdi, rax
    rdi = v7921;

    // 0x14057f35d: mov r12, qword ptr [rbp - 0x80]
    r12 = v5417;

    // 0x14057f361: xor rax, r12
    rax = t318;

    // 0x14057f364: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6402;

    // 0x14057f36b: sub rax, rsi
    rax = t319;

    // 0x14057f378: add rcx, rax
    rcx = t320;

    // 0x14057f37b: mov r14, r9
    r14 = v7787;

    // 0x14057f37e: or r14, qword ptr [rbp - 0x108]
    r14 = t321;

    // 0x14057f385: imul rcx, r14
    rcx = t322;

    // 0x14057f389: add rcx, rsi
    rcx = t323;

    // 0x14057f38c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5802;

    // 0x14057f3a4: xor rax, r12
    rax = t324;

    // 0x14057f3b1: add rcx, rax
    rcx = t325;

    // 0x14057f3b4: imul rcx, r14
    rcx = t326;

    // 0x14057f3bc: add rcx, qword ptr [rbp - 0x68]
    rcx = t327;

    // 0x14057f3c7: mov eax, r12d
    rax = t328;

    // 0x14057f3ca: xor al, 0xbd
    rax = t329;

    // 0x14057f3cc: add al, 0xc3
    rax = t330;

    // 0x14057f3ce: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4924;

    // 0x14057f3db: movzx eax, al
    rax = t331;

    // 0x14057f3de: or rax, rcx
    rax = t332;

    // 0x14057f3eb: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6144;

    // 0x14057f3f2: mov rsi, r9
    rsi = v8111;

    // 0x14057f3fc: mov rcx, rsi
    rcx = v8122;

    // 0x14057f403: mov rdi, rsi
    rdi = v8122;

    // 0x14057f421: mov rcx, r9
    rcx = v8167;

    // 0x14057f428: mov r8, r9
    r8 = v8167;

    // 0x14057f45a: mov rsi, rbx
    rsi = v8229;

    // 0x14057f45d: sub rsi, rax
    rsi = t333;

    // 0x14057f460: mov r13, qword ptr [rbp - 0x38]
    r13 = v6703;

    // 0x14057f464: mov rdx, r13
    rdx = v8247;

    // 0x14057f467: mov r15, qword ptr [rbp - 0x118]
    r15 = v6253;

    // 0x14057f46e: or rdx, r15
    rdx = v8251;

    // 0x14057f47b: mov r11, qword ptr [rbp - 0x28]
    r11 = v5052;

    // 0x14057f47f: mov r8, r11
    r8 = v8262;

    // 0x14057f489: mov rcx, r8
    rcx = v8273;

    // 0x14057f490: mov r9, r8
    r9 = v8273;

    // 0x14057f49a: imul rdx, rsi
    rdx = t334;

    // 0x14057f4af: mov rcx, r11
    rcx = v8315;

    // 0x14057f4b6: mov r10, r11
    r10 = v8315;

    // 0x14057f4ef: sub rsi, rax
    rsi = t335;

    // 0x14057f4f2: lea rcx, [rax + rdx]
    rcx = t336;

    // 0x14057f4fd: mov rax, qword ptr [rbp - 0xc8]
    rax = v6415;

    // 0x14057f504: sub rax, rcx
    rax = t337;

    // 0x14057f50e: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6813;

    // 0x14057f515: imul rax, rcx
    rax = t338;

    // 0x14057f520: sub rsi, rax
    rsi = t339;

    // 0x14057f523: sub rsi, rdx
    rsi = t340;

    // 0x14057f52d: mov rax, r15
    rax = v8251;

    // 0x14057f530: or rax, rcx
    rax = t341;

    // 0x14057f533: or rax, r14
    rax = t342;

    // 0x14057f536: mov rcx, r13
    rcx = v8247;

    // 0x14057f539: or rcx, qword ptr [rbp - 0x78]
    rcx = v7193;

    // 0x14057f53d: or rcx, rax
    rcx = t343;

    // 0x14057f540: mov rax, qword ptr [rbp - 0x20]
    rax = v6441;

    // 0x14057f544: sub rax, qword ptr [rbp - 0x58]
    rax = t344;

    // 0x14057f548: or rcx, qword ptr [rbp - 0x50]
    rcx = v8514;

    // 0x14057f54c: imul rcx, rax
    rcx = t345;

    // 0x14057f55e: xor rax, r12
    rax = t346;

    // 0x14057f56b: add rdx, rax
    rdx = t347;

    // 0x14057f582: mov eax, dword ptr [rbp - 0xe0]
    rax = t348;

    // 0x14057f588: and al, byte ptr [rbp - 2]
    rax = t349;

    // 0x14057f58b: movzx eax, al
    rax = t350;

    // 0x14057f58e: mov ecx, dword ptr [rbp - 0x60]
    rcx = t351;

    // 0x14057f591: and ecx, eax
    rcx = t352;

    // 0x14057f593: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6389;

    // 0x14057f597: add rsi, qword ptr [rbp - 0xf8]
    rsi = t353;

    // 0x14057f5ac: add rax, rsi
    rax = t354;

    // 0x14057f5af: add rax, qword ptr [rbp - 0x48]
    rax = t355;

    // 0x14057f5b3: mov r9, rax
    r9 = v8648;

    // 0x14057f5c0: add r15, rsi
    r15 = t356;

    // 0x14057f5c3: add r15, qword ptr [rbp - 0x128]
    r15 = t357;

    // 0x14057f5d4: add rax, rsi
    rax = t358;

    // 0x14057f5d7: mov r14d, r9d
    r14 = t359;

    // 0x14057f5da: sub r14d, eax
    r14 = t360;

    // 0x14057f5dd: imul r14d, ecx
    r14 = t361;

    // 0x14057f5e1: add r14d, eax
    r14 = t362;

    // 0x14057f5e8: shr rax, 0x20
    rax = t363;

    // 0x14057f5ec: shr r9, 0x20
    r9 = t364;

    // 0x14057f5f0: sub r9d, eax
    r9 = t365;

    // 0x14057f5f3: imul r9d, ecx
    r9 = t366;

    // 0x14057f5f7: add r9d, eax
    r9 = t367;

    // 0x14057f5fe: mov esi, r15d
    rsi = t368;

    // 0x14057f601: sub esi, r14d
    rsi = t369;

    // 0x14057f609: shr r15, 0x20
    r15 = t370;

    // 0x14057f60d: sub r15d, r9d
    r15 = t371;

    // 0x14057f614: or eax, ecx
    rax = t352;

    // 0x14057f61f: mov r9d, dword ptr [rbp - 8]
    r9 = t372;

    // 0x14057f62d: sub ecx, edx
    rcx = t373;

    // 0x14057f62f: imul ecx, eax
    rcx = t374;

    // 0x14057f632: mov edi, r12d
    rdi = t375;

    // 0x14057f635: and edi, 1
    rdi = t376;

    // 0x14057f63b: and r9d, edi
    r9 = t377;

    // 0x14057f63e: add ecx, edx
    rcx = t378;

    // 0x14057f640: mov r10, qword ptr [rbp - 0x88]
    r10 = v6456;

    // 0x14057f64a: sub r11d, ecx
    r11 = t379;

    // 0x14057f64d: imul r11d, r9d
    r11 = t380;

    // 0x14057f651: mov edi, r9d
    rdi = t377;

    // 0x14057f654: add r11d, ecx
    r11 = t381;

    // 0x14057f657: shr rdx, 0x20
    rdx = t382;

    // 0x14057f65f: sub ebx, edx
    rbx = t383;

    // 0x14057f661: imul ebx, eax
    rbx = t384;

    // 0x14057f664: add ebx, edx
    rbx = t385;

    // 0x14057f666: mov rax, r10
    rax = v8902;

    // 0x14057f66d: sub eax, ebx
    rax = t386;

    // 0x14057f66f: imul eax, r9d
    rax = t387;

    // 0x14057f673: add eax, ebx
    rax = t388;

    // 0x14057f675: mov r8, rax
    r8 = v8992;

    // 0x14057f682: xor rax, r12
    rax = t389;

    // 0x14057f68f: add r13, rax
    r13 = t390;

    // 0x14057f69c: mov rax, qword ptr [rbp - 0x40]
    rax = v8619;

    // 0x14057f6a0: add r14, rax
    r14 = t391;

    // 0x14057f6a3: add r14, qword ptr [rbp - 0x130]
    r14 = t392;

    // 0x14057f6b4: add r10, rax
    r10 = t393;

    // 0x14057f6b7: add r10, qword ptr [rbp - 0x120]
    r10 = t394;

    // 0x14057f6be: mov eax, r13d
    rax = t395;

    // 0x14057f6c1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8704;

    // 0x14057f6c5: sub eax, edx
    rax = t396;

    // 0x14057f6c7: mov r9, rsi
    r9 = v8785;

    // 0x14057f6ce: sub eax, r9d
    rax = t396;

    // 0x14057f6d1: imul eax, edi
    rax = t397;

    // 0x14057f6d7: shr r13, 0x20
    r13 = t398;

    // 0x14057f6db: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8752;

    // 0x14057f6df: sub r13d, esi
    r13 = t399;

    // 0x14057f6e2: mov rbx, r15
    rbx = v8805;

    // 0x14057f6e9: sub r13d, ebx
    r13 = t399;

    // 0x14057f6ec: imul r13d, edi
    r13 = t400;

    // 0x14057f6f0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8384;

    // 0x14057f6f7: mov edi, r11d
    rdi = t381;

    // 0x14057f6fe: sub r15d, r11d
    r15 = t401;

    // 0x14057f70c: sub ecx, r8d
    rcx = t402;

    // 0x14057f70f: mov r11, r8
    r11 = v9000;

    // 0x14057f71c: mov r8, rcx
    r8 = v9207;

    // 0x14057f723: mov r12d, r14d
    r12 = t403;

    // 0x14057f726: sub r12d, edx
    r12 = t404;

    // 0x14057f729: sub r12d, r9d
    r12 = t404;

    // 0x14057f72c: mov r9d, dword ptr [rbp - 8]
    r9 = t397;

    // 0x14057f730: sub r12d, r9d
    r12 = t405;

    // 0x14057f737: shr r14, 0x20
    r14 = t406;

    // 0x14057f73b: sub r14d, esi
    r14 = t407;

    // 0x14057f73e: mov rdx, rsi
    rdx = v9113;

    // 0x14057f741: sub r14d, ebx
    r14 = t407;

    // 0x14057f744: sub r14d, r13d
    r14 = t408;

    // 0x14057f747: imul r14d, eax
    r14 = 0x0;

    // 0x14057f74b: mov rbx, qword ptr [rbp - 0x98]
    rbx = v8470;

    // 0x14057f757: mov rax, qword ptr [rbp - 0x58]
    rax = v4937;

    // 0x14057f75f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4924;

    // 0x14057f766: sub ecx, edi
    rcx = t409;

    // 0x14057f768: sub ecx, r15d
    rcx = t409;

    // 0x14057f76b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7193;

    // 0x14057f76f: imul ecx, esi
    rcx = t410;

    // 0x14057f779: sub eax, r11d
    rax = t411;

    // 0x14057f77c: sub eax, r8d
    rax = t411;

    // 0x14057f77f: imul eax, esi
    rax = t412;

    // 0x14057f786: mov r11d, r10d
    r11 = t413;

    // 0x14057f789: sub r11d, dword ptr [rbp - 0x20]
    r11 = t414;

    // 0x14057f78d: sub r11d, dword ptr [rbp - 0x48]
    r11 = t414;

    // 0x14057f791: sub r11d, r9d
    r11 = t415;

    // 0x14057f794: sub r11d, r12d
    r11 = t415;

    // 0x14057f797: imul r11d, esi
    r11 = t416;

    // 0x14057f79b: mov rax, rsi
    rax = v9342;

    // 0x14057f79e: shr r10, 0x20
    r10 = t417;

    // 0x14057f7a2: sub r10d, edx
    r10 = t418;

    // 0x14057f7a5: sub r10d, dword ptr [rbp - 0x60]
    r10 = t418;

    // 0x14057f7a9: sub r10d, r13d
    r10 = t419;

    // 0x14057f7ac: sub r10d, r14d
    r10 = t419;

    // 0x14057f7af: imul r10d, eax
    r10 = t420;

    // 0x14057f7ba: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7975;

    // 0x14057f7be: or rax, rdx
    rax = t421;

    // 0x14057f7c1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8426;

    // 0x14057f7c8: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8447;

    // 0x14057f7cf: sub rcx, rsi
    rcx = t422;

    // 0x14057f7d2: sub rcx, rbx
    rcx = v9512;

    // 0x14057f7d5: imul rcx, rax
    rcx = t423;

    // 0x14057f7d9: add rsi, qword ptr [rbp - 0xb8]
    rsi = t424;

    // 0x14057f7e0: add rsi, rbx
    rsi = v9532;

    // 0x14057f7e3: add rsi, rcx
    rsi = t425;

    // 0x14057f7e6: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5802;

    // 0x14057f7f4: mov rax, qword ptr [rbp - 0xf0]
    rax = v5584;

    // 0x14057f7fb: mov rsi, qword ptr [rbp - 0x138]
    rsi = v6428;

    // 0x14057f802: sub rax, rsi
    rax = t426;

    // 0x14057f805: imul rax, rdx
    rax = t427;

    // 0x14057f809: add rax, rsi
    rax = t428;

    // 0x14057f813: mov rax, qword ptr [rbp - 0x38]
    rax = t429;

    // 0x14057f81e: mov rax, qword ptr [rbp - 0xe8]
    rax = v5379;

    // 0x14057f825: mov ebx, dword ptr [rbp - 0xc]
    rbx = t376;

    // 0x14057f828: and ebx, eax
    rbx = t430;

    // 0x14057f82a: mov ecx, dword ptr [rbp - 0x18]
    rcx = t431;

    // 0x14057f82d: and ecx, eax
    rcx = t432;

    // 0x14057f82f: and ecx, dword ptr [rbp - 0xd4]
    rcx = t433;

    // 0x14057f842: mov rax, qword ptr [rbp - 0x40]
    rax = v8619;

    // 0x14057f846: add rcx, rax
    rcx = t434;

    // 0x14057f849: add rcx, qword ptr [rbp - 0xa0]
    rcx = t435;

    // 0x14057f85a: add rdx, rax
    rdx = t436;

    // 0x14057f85d: add rdx, 0x3bf9d
    rdx = t437;

    // 0x14057f864: mov edi, edx
    rdi = t438;

    // 0x14057f866: mov r8, qword ptr [rbp - 0x88]
    r8 = v9000;

    // 0x14057f86d: sub edi, r8d
    rdi = t439;

    // 0x14057f870: mov rax, qword ptr [rbp - 0x28]
    rax = v9207;

    // 0x14057f874: sub edi, eax
    rdi = t439;

    // 0x14057f876: mov r9, qword ptr [rbp - 0x58]
    r9 = v9378;

    // 0x14057f87a: sub edi, r9d
    rdi = t440;

    // 0x14057f87d: imul edi, ebx
    rdi = t441;

    // 0x14057f883: mov esi, ecx
    rsi = t442;

    // 0x14057f885: sub esi, r8d
    rsi = t443;

    // 0x14057f888: sub esi, eax
    rsi = t443;

    // 0x14057f88a: sub esi, r9d
    rsi = t444;

    // 0x14057f88d: sub esi, edi
    rsi = t445;

    // 0x14057f88f: imul esi, dword ptr [rbp - 0x18]
    rsi = t446;

    // 0x14057f893: shr rdx, 0x20
    rdx = t447;

    // 0x14057f897: mov rax, qword ptr [rbp - 0x20]
    rax = v8704;

    // 0x14057f89b: sub edx, eax
    rdx = t448;

    // 0x14057f89d: mov r8, qword ptr [rbp - 0x48]
    r8 = v8785;

    // 0x14057f8a1: sub edx, r8d
    rdx = t448;

    // 0x14057f8a4: mov r9d, dword ptr [rbp - 8]
    r9 = t397;

    // 0x14057f8a8: sub edx, r9d
    rdx = t449;

    // 0x14057f8ab: sub edx, r12d
    rdx = t449;

    // 0x14057f8ae: sub edx, r11d
    rdx = t450;

    // 0x14057f8b1: imul edx, ebx
    rdx = t451;

    // 0x14057f8b4: shr rcx, 0x20
    rcx = t452;

    // 0x14057f8b8: sub ecx, eax
    rcx = t453;

    // 0x14057f8ba: sub ecx, r8d
    rcx = t453;

    // 0x14057f8bd: sub ecx, r9d
    rcx = t454;

    // 0x14057f8c0: sub ecx, r12d
    rcx = t454;

    // 0x14057f8c3: sub ecx, r11d
    rcx = t455;

    // 0x14057f8c6: sub ecx, edx
    rcx = t456;

    // 0x14057f8c8: mov ebx, dword ptr [rbp - 0x18]
    rbx = t433;

    // 0x14057f8cb: imul ecx, ebx
    rcx = t457;

    // 0x14057f8ce: or ebx, dword ptr [rbp - 0xc]
    rbx = t458;

    // 0x14057f8d1: mov rax, qword ptr [rbp - 0x80]
    rax = v5417;

    // 0x14057f8d5: xor eax, 0xc06b90ee
    rax = t459;

    // 0x14057f8da: mov r9d, dword ptr [rbp - 0x2c]
    r9 = t381;

    // 0x14057f8de: sub eax, r9d
    rax = t460;

    // 0x14057f8e1: sub eax, r15d
    rax = t460;

    // 0x14057f8e4: mov r8, qword ptr [rbp - 0x90]
    r8 = v9345;

    // 0x14057f8eb: sub eax, r8d
    rax = t461;

    // 0x14057f8ee: add eax, 0xc2a1c372
    rax = t462;

    // 0x14057f8f3: imul eax, ebx
    rax = t463;

    // 0x14057f8f6: add r15d, r9d
    r15 = t381;

    // 0x14057f8f9: add r15d, r8d
    r15 = t464;

    // 0x14057f8fc: add r15d, eax
    r15 = t465;

    // 0x14057f8ff: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5802;

    // 0x14057f90d: mov rax, qword ptr [rbp - 0x28]
    rax = v9207;

    // 0x14057f911: add eax, dword ptr [rbp - 0x88]
    rax = t388;

    // 0x14057f917: add eax, dword ptr [rbp - 0x58]
    rax = t466;

    // 0x14057f91a: add eax, edi
    rax = t467;

    // 0x14057f91c: add eax, esi
    rax = t468;

    // 0x14057f925: mov rax, qword ptr [rbp - 0x20]
    rax = v8704;

    // 0x14057f929: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8785;

    // 0x14057f92d: add eax, esi
    rax = t362;

    // 0x14057f92f: add eax, dword ptr [rbp - 8]
    rax = t469;

    // 0x14057f932: add eax, r12d
    rax = t469;

    // 0x14057f935: add eax, r11d
    rax = t470;

    // 0x14057f938: add eax, edx
    rax = t471;

    // 0x14057f93a: add ecx, eax
    rcx = t472;

    // 0x14057f943: mov rax, qword ptr [rbp - 0x68]
    rax = v8752;

    // 0x14057f947: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8805;

    // 0x14057f94b: add eax, ecx
    rax = t367;

    // 0x14057f94d: add eax, r13d
    rax = t473;

    // 0x14057f950: add eax, r14d
    rax = t473;

    // 0x14057f953: add r10d, eax
    r10 = t474;

    // 0x14057f967: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8619;

    // 0x14057f96b: add rax, rcx
    rax = t475;

    // 0x14057f96e: add rax, 0x44520
    rax = t476;

    // 0x14057f97b: mov r12, r8
    r12 = v9998;

    // 0x14057f97e: mov rax, qword ptr [rbp - 0x80]
    rax = v5417;

    // 0x14057f982: not al
    rax = t477;

    // 0x14057f984: movzx eax, al
    rax = t478;

    // 0x14057f987: and eax, 1
    rax = t479;

    // 0x14057f98a: mov rcx, qword ptr [rbp - 0x100]
    rcx = t480;

    // 0x14057f991: or rcx, rax
    rcx = t481;

    // 0x14057f994: or rcx, qword ptr [rbp - 0x50]
    rcx = v10210;

    // 0x14057f9a9: imul rdx, rcx
    rdx = t482;

    // 0x14057f9b7: imul rax, rcx
    rax = t483;

    // 0x14057f9c5: add rcx, rax
    rcx = t484;

    // 0x14057f9c8: imul rcx, qword ptr [rbp - 0x70]
    rcx = t485;

    // 0x14057f9cd: add rdx, qword ptr [rbp - 0xf8]
    rdx = t486;

    // 0x14057f9d4: add rdx, rcx
    rdx = t487;

    // 0x14057f9e1: add rax, rdx
    rax = t488;

    // 0x14057f9e4: add rax, qword ptr [rbp - 0xa8]
    rax = t489;

    // 0x14057f9f2: pop rbp
    rbp = v3756;
    rsp = 0x7fff001fee08;

    // 0x1404479a0: mov rbp, qword ptr [r12 + 0x19c]
    rbp = t490;

    // 0x1404479a8: mov ecx, dword ptr [r12 + 0x198]
    rcx = t465;

    // 0x1403ea329: call 0x14038d063
    *(uint64_t*)0x7fff001fee38 = 0x1403ea32e;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t491;
    *(uint8_t*)0x7fff001fee4e = t492;
    *(uint8_t*)0x7fff001fee4d = t493;
    *(uint8_t*)0x7fff001fee4c = t494;
    *(uint8_t*)0x7fff001fee4b = t495;
    *(uint8_t*)0x7fff001fee4a = t496;
    *(uint8_t*)0x7fff001fee49 = t497;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t498;
    *(uint8_t*)0x7fff001fee76 = t499;
    *(uint8_t*)0x7fff001fee75 = t500;
    *(uint8_t*)0x7fff001fee74 = t501;
    *(uint8_t*)0x7fff001fee73 = t502;
    *(uint8_t*)0x7fff001fee72 = t503;
    *(uint8_t*)0x7fff001fee71 = t504;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t505;
    *(uint8_t*)0x7fff001fee96 = t506;
    *(uint8_t*)0x7fff001fee95 = t507;
    *(uint8_t*)0x7fff001fee94 = t508;
    *(uint8_t*)0x7fff001fee93 = t509;
    *(uint8_t*)0x7fff001fee92 = t510;
    *(uint8_t*)0x7fff001fee91 = t511;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t512;
    *(uint8_t*)0x7fff001feece = t513;
    *(uint8_t*)0x7fff001feecd = t514;
    *(uint8_t*)0x7fff001feecc = t515;
    *(uint8_t*)0x7fff001feecb = t516;
    *(uint8_t*)0x7fff001feeca = t517;
    *(uint8_t*)0x7fff001feec9 = t518;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t519;
    *(uint8_t*)0x7fff001fee26 = t520;
    *(uint8_t*)0x7fff001fee25 = t521;
    *(uint8_t*)0x7fff001fee24 = t522;
    *(uint8_t*)0x7fff001fee23 = t523;
    *(uint8_t*)0x7fff001fee22 = t524;
    *(uint8_t*)0x7fff001fee21 = t525;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t526;
    *(uint8_t*)0x7fff001fef2e = t527;
    *(uint8_t*)0x7fff001fef2d = t528;
    *(uint8_t*)0x7fff001fef2c = t529;
    *(uint8_t*)0x7fff001fef2b = t530;
    *(uint8_t*)0x7fff001fef2a = t531;
    *(uint8_t*)0x7fff001fef29 = t532;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t533;
    *(uint8_t*)0x7fff001fef3e = t534;
    *(uint8_t*)0x7fff001fef3d = t535;
    *(uint8_t*)0x7fff001fef3c = t536;
    *(uint8_t*)0x7fff001fef3b = t537;
    *(uint8_t*)0x7fff001fef3a = t538;
    *(uint8_t*)0x7fff001fef39 = t539;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t540;
    *(uint8_t*)0x7fff001fef46 = t541;
    *(uint8_t*)0x7fff001fef45 = t542;
    *(uint8_t*)0x7fff001fef44 = t543;
    *(uint8_t*)0x7fff001fef43 = t544;
    *(uint8_t*)0x7fff001fef42 = t545;
    *(uint8_t*)0x7fff001fef41 = t546;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t547;
    *(uint8_t*)0x7fff001fef66 = t548;
    *(uint8_t*)0x7fff001fef65 = t549;
    *(uint8_t*)0x7fff001fef64 = t550;
    *(uint8_t*)0x7fff001fef63 = t551;
    *(uint8_t*)0x7fff001fef62 = t552;
    *(uint8_t*)0x7fff001fef61 = t553;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t554;
    *(uint8_t*)0x7fff001fef96 = t555;
    *(uint8_t*)0x7fff001fef95 = t556;
    *(uint8_t*)0x7fff001fef94 = t557;
    *(uint8_t*)0x7fff001fef93 = t558;
    *(uint8_t*)0x7fff001fef92 = t559;
    *(uint8_t*)0x7fff001fef91 = t560;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t561;
    *(uint8_t*)0x7fff001fef9e = t562;
    *(uint8_t*)0x7fff001fef9d = t563;
    *(uint8_t*)0x7fff001fef9c = t564;
    *(uint8_t*)0x7fff001fef9b = t565;
    *(uint8_t*)0x7fff001fef9a = t566;
    *(uint8_t*)0x7fff001fef99 = t567;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t568;
    *(uint8_t*)0x7fff001fefb6 = t569;
    *(uint8_t*)0x7fff001fefb5 = t570;
    *(uint8_t*)0x7fff001fefb4 = t571;
    *(uint8_t*)0x7fff001fefb3 = t572;
    *(uint8_t*)0x7fff001fefb2 = t573;
    *(uint8_t*)0x7fff001fefb1 = t574;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ea338: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410e3b65: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410e3b73: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1410e3b88: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1401d53d9: push rbp
    *(uint8_t*)0x7fff001fee37 = t547;
    *(uint8_t*)0x7fff001fee36 = t548;
    *(uint8_t*)0x7fff001fee35 = t549;
    *(uint8_t*)0x7fff001fee34 = t550;
    *(uint8_t*)0x7fff001fee33 = t551;
    *(uint8_t*)0x7fff001fee32 = t552;
    *(uint8_t*)0x7fff001fee31 = t553;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401d550f: cmp r10, rcx
    *(bytes<0>*)<sym> = t575;

    // 0x1401d5516: and edi, ebx
    *(bytes<0>*)<sym> = t576;

    // 0x1401d552f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xb9aefdfe5f17aca6;

    // 0x1401d5636: cmp r15, rcx
    *(bytes<0>*)<sym> = t577;

    // 0x1401d56be: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t578;
    *(uint8_t*)0x7fff001fee46 = t579;
    *(uint8_t*)0x7fff001fee45 = t580;
    *(uint8_t*)0x7fff001fee44 = t581;
    *(uint8_t*)0x7fff001fee43 = t582;
    *(uint8_t*)0x7fff001fee42 = t583;
    *(uint8_t*)0x7fff001fee41 = t584;
    *(uint64_t*)0x7fff001fee40 = v3602;

    // 0x1401d56c2: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t585;
    *(uint8_t*)0x7fff001fef66 = t586;
    *(uint8_t*)0x7fff001fef65 = t587;
    *(uint8_t*)0x7fff001fef64 = t588;
    *(uint8_t*)0x7fff001fef63 = t589;
    *(uint8_t*)0x7fff001fef62 = t590;
    *(uint8_t*)0x7fff001fef61 = t591;
    *(uint64_t*)0x7fff001fef60 = v3633;

    // 0x1401d56e4: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xff;
    *(uint8_t*)0x7fff001fefde = 0xff;
    *(uint8_t*)0x7fff001fefdd = 0xff;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0xff;
    *(uint8_t*)0x7fff001fefda = 0xff;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v3676;

    // 0x1401d56fc: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t592;
    *(uint8_t*)0x7fff001fefe6 = t593;
    *(uint8_t*)0x7fff001fefe5 = t594;
    *(uint8_t*)0x7fff001fefe4 = t595;
    *(uint8_t*)0x7fff001fefe3 = t596;
    *(uint8_t*)0x7fff001fefe2 = t597;
    *(uint8_t*)0x7fff001fefe1 = t598;
    *(uint64_t*)0x7fff001fefe0 = v3705;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v3760;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t599;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v2075;
    *(uint8_t*)0x7fff001fee1e = v2076;
    *(uint8_t*)0x7fff001fee1d = v2077;
    *(uint8_t*)0x7fff001fee1c = v2078;
    *(uint8_t*)0x7fff001fee1b = v2079;
    *(uint8_t*)0x7fff001fee1a = v2080;
    *(uint8_t*)0x7fff001fee19 = v2081;
    *(uint8_t*)0x7fff001fee17 = v3644;
    *(uint8_t*)0x7fff001fee16 = v3645;
    *(uint8_t*)0x7fff001fee15 = v3646;
    *(uint8_t*)0x7fff001fee14 = v3647;
    *(uint8_t*)0x7fff001fee13 = v3648;
    *(uint8_t*)0x7fff001fee12 = v3649;
    *(uint8_t*)0x7fff001fee11 = v3650;
    *(uint128_t*)0x7fff001fee10 = v3793;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t600;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v2143;
    *(uint8_t*)0x7fff001fee4e = v2144;
    *(uint8_t*)0x7fff001fee4d = v2145;
    *(uint8_t*)0x7fff001fee4c = v2146;
    *(uint8_t*)0x7fff001fee4b = v2147;
    *(uint8_t*)0x7fff001fee4a = v2148;
    *(uint8_t*)0x7fff001fee49 = v2149;
    *(uint8_t*)0x7fff001fee47 = v2124;
    *(uint8_t*)0x7fff001fee46 = v2125;
    *(uint8_t*)0x7fff001fee45 = v2126;
    *(uint8_t*)0x7fff001fee44 = v2127;
    *(uint8_t*)0x7fff001fee43 = v2128;
    *(uint8_t*)0x7fff001fee42 = v2129;
    *(uint8_t*)0x7fff001fee41 = v2130;
    *(uint128_t*)0x7fff001fee40 = v3908;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x60;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x4;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x6000000004000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t601;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v2184;
    *(uint8_t*)0x7fff001fee6e = v2185;
    *(uint8_t*)0x7fff001fee6d = v2186;
    *(uint8_t*)0x7fff001fee6c = v2187;
    *(uint8_t*)0x7fff001fee6b = v2188;
    *(uint8_t*)0x7fff001fee6a = v2189;
    *(uint8_t*)0x7fff001fee69 = v2190;
    *(uint8_t*)0x7fff001fee68 = v2191;
    *(uint8_t*)0x7fff001fee67 = v2165;
    *(uint8_t*)0x7fff001fee66 = v2166;
    *(uint8_t*)0x7fff001fee65 = v2167;
    *(uint8_t*)0x7fff001fee64 = v2168;
    *(uint8_t*)0x7fff001fee63 = v2169;
    *(uint8_t*)0x7fff001fee62 = v2170;
    *(uint8_t*)0x7fff001fee61 = v2171;
    *(uint128_t*)0x7fff001fee60 = v3985;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t602;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v2233;
    *(uint8_t*)0x7fff001fee9e = v2234;
    *(uint8_t*)0x7fff001fee9d = v2235;
    *(uint8_t*)0x7fff001fee9c = v2236;
    *(uint8_t*)0x7fff001fee9b = v2237;
    *(uint8_t*)0x7fff001fee9a = v2238;
    *(uint8_t*)0x7fff001fee99 = v2239;
    *(uint8_t*)0x7fff001fee97 = v2214;
    *(uint8_t*)0x7fff001fee96 = v2215;
    *(uint8_t*)0x7fff001fee95 = v2216;
    *(uint8_t*)0x7fff001fee94 = v2217;
    *(uint8_t*)0x7fff001fee93 = v2218;
    *(uint8_t*)0x7fff001fee92 = v2219;
    *(uint8_t*)0x7fff001fee91 = v2220;
    *(uint128_t*)0x7fff001fee90 = v4100;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x2;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x7fff001ff0000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x1;
    *(uint8_t*)0x7fff001feed3 = 0x40;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x3d;
    *(uint128_t*)0x7fff001feed0 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t603;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v2450;
    *(uint8_t*)0x7fff001feefe = v2451;
    *(uint8_t*)0x7fff001feefd = v2452;
    *(uint8_t*)0x7fff001feefc = v2453;
    *(uint8_t*)0x7fff001feefb = v2454;
    *(uint8_t*)0x7fff001feefa = v2455;
    *(uint8_t*)0x7fff001feef9 = v2456;
    *(uint8_t*)0x7fff001feef8 = v2457;
    *(uint8_t*)0x7fff001feef7 = v2431;
    *(uint8_t*)0x7fff001feef6 = v2432;
    *(uint8_t*)0x7fff001feef5 = v2433;
    *(uint8_t*)0x7fff001feef4 = v2434;
    *(uint8_t*)0x7fff001feef3 = v2435;
    *(uint8_t*)0x7fff001feef2 = v2436;
    *(uint8_t*)0x7fff001feef1 = v2437;
    *(uint128_t*)0x7fff001feef0 = v4329;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t604;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v2472;
    *(uint8_t*)0x7fff001fef0e = v2473;
    *(uint8_t*)0x7fff001fef0d = v2474;
    *(uint8_t*)0x7fff001fef0c = v2475;
    *(uint8_t*)0x7fff001fef0b = v2476;
    *(uint8_t*)0x7fff001fef0a = v2477;
    *(uint8_t*)0x7fff001fef09 = v2478;
    *(uint8_t*)0x7fff001fef07 = v2461;
    *(uint8_t*)0x7fff001fef06 = v2462;
    *(uint8_t*)0x7fff001fef05 = v2463;
    *(uint8_t*)0x7fff001fef04 = v2464;
    *(uint8_t*)0x7fff001fef03 = v2465;
    *(uint8_t*)0x7fff001fef02 = v2466;
    *(uint8_t*)0x7fff001fef01 = v2467;
    *(uint128_t*)0x7fff001fef00 = v4368;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t605;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v2494;
    *(uint8_t*)0x7fff001fef1e = v2495;
    *(uint8_t*)0x7fff001fef1d = v2496;
    *(uint8_t*)0x7fff001fef1c = v2497;
    *(uint8_t*)0x7fff001fef1b = v2498;
    *(uint8_t*)0x7fff001fef1a = v2499;
    *(uint8_t*)0x7fff001fef19 = v2500;
    *(uint8_t*)0x7fff001fef17 = v2483;
    *(uint8_t*)0x7fff001fef16 = v2484;
    *(uint8_t*)0x7fff001fef15 = v2485;
    *(uint8_t*)0x7fff001fef14 = v2486;
    *(uint8_t*)0x7fff001fef13 = v2487;
    *(uint8_t*)0x7fff001fef12 = v2488;
    *(uint8_t*)0x7fff001fef11 = v2489;
    *(uint128_t*)0x7fff001fef10 = v4407;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t606;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v2535;
    *(uint8_t*)0x7fff001fef3e = v2536;
    *(uint8_t*)0x7fff001fef3d = v2537;
    *(uint8_t*)0x7fff001fef3c = v2538;
    *(uint8_t*)0x7fff001fef3b = v2539;
    *(uint8_t*)0x7fff001fef3a = v2540;
    *(uint8_t*)0x7fff001fef39 = v2541;
    *(uint8_t*)0x7fff001fef37 = v3655;
    *(uint8_t*)0x7fff001fef36 = v3656;
    *(uint8_t*)0x7fff001fef35 = v3657;
    *(uint8_t*)0x7fff001fef34 = v3658;
    *(uint8_t*)0x7fff001fef33 = v3659;
    *(uint8_t*)0x7fff001fef32 = v3660;
    *(uint8_t*)0x7fff001fef31 = v3661;
    *(uint128_t*)0x7fff001fef30 = v4484;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t607;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef6f = v2595;
    *(uint8_t*)0x7fff001fef6e = v2596;
    *(uint8_t*)0x7fff001fef6d = v2597;
    *(uint8_t*)0x7fff001fef6c = v2598;
    *(uint8_t*)0x7fff001fef6b = v2599;
    *(uint8_t*)0x7fff001fef6a = v2600;
    *(uint8_t*)0x7fff001fef69 = v2601;
    *(uint8_t*)0x7fff001fef67 = v2584;
    *(uint8_t*)0x7fff001fef66 = v2585;
    *(uint8_t*)0x7fff001fef65 = v2586;
    *(uint8_t*)0x7fff001fef64 = v2587;
    *(uint8_t*)0x7fff001fef63 = v2588;
    *(uint8_t*)0x7fff001fef62 = v2589;
    *(uint8_t*)0x7fff001fef61 = v2590;
    *(uint128_t*)0x7fff001fef60 = v4599;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t608;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef8f = v2644;
    *(uint8_t*)0x7fff001fef8e = v2645;
    *(uint8_t*)0x7fff001fef8d = v2646;
    *(uint8_t*)0x7fff001fef8c = v2647;
    *(uint8_t*)0x7fff001fef8b = v2648;
    *(uint8_t*)0x7fff001fef8a = v2649;
    *(uint8_t*)0x7fff001fef89 = v2650;
    *(uint8_t*)0x7fff001fef88 = v2651;
    *(uint8_t*)0x7fff001fef87 = v2625;
    *(uint8_t*)0x7fff001fef86 = v2626;
    *(uint8_t*)0x7fff001fef85 = v2627;
    *(uint8_t*)0x7fff001fef84 = v2628;
    *(uint8_t*)0x7fff001fef83 = v2629;
    *(uint8_t*)0x7fff001fef82 = v2630;
    *(uint8_t*)0x7fff001fef81 = v2631;
    *(uint128_t*)0x7fff001fef80 = v4676;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0xffffffffffffffd00000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140185b5d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee17 = t609;
    *(uint8_t*)0x7fff001fee16 = t610;
    *(uint8_t*)0x7fff001fee15 = t611;
    *(uint8_t*)0x7fff001fee14 = t612;
    *(uint8_t*)0x7fff001fee13 = t613;
    *(uint8_t*)0x7fff001fee12 = t614;
    *(uint8_t*)0x7fff001fee11 = t615;
    *(uint64_t*)0x7fff001fee10 = v4814;

    // 0x140185b6b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefa8 = v4833;

    // 0x140185b7d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefb0 = v4846;

    // 0x140185b92: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefbf = t616;
    *(uint8_t*)0x7fff001fefbe = t617;
    *(uint8_t*)0x7fff001fefbd = t618;
    *(uint8_t*)0x7fff001fefbc = t619;
    *(uint8_t*)0x7fff001fefbb = t620;
    *(uint8_t*)0x7fff001fefba = t621;
    *(uint8_t*)0x7fff001fefb9 = t622;
    *(uint64_t*)0x7fff001fefb8 = v4861;

    // 0x14057e97e: push rbp
    *(uint8_t*)0x7fff001fee07 = t623;
    *(uint8_t*)0x7fff001fee06 = t624;
    *(uint8_t*)0x7fff001fee05 = t625;
    *(uint8_t*)0x7fff001fee04 = t626;
    *(uint8_t*)0x7fff001fee03 = t627;
    *(uint8_t*)0x7fff001fee02 = t628;
    *(uint8_t*)0x7fff001fee01 = t629;
    *(uint64_t*)0x7fff001fee00 = v3756;

    // 0x14057e999: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001fed70 = v4924;

    // 0x14057e9a8: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001feda8 = v4937;

    // 0x14057ea52: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x37c9c05754093c3f;

    // 0x14057ea6c: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fedd8 = v5052;

    // 0x14057ea92: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fed88 = v5116;

    // 0x14057eaa2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd657723827d5c534;

    // 0x14057eaea: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe3865c371091f170;

    // 0x14057eafb: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fedb0 = v5340;

    // 0x14057eb0f: cmp rax, rcx
    *(bytes<0>*)<sym> = t630;

    // 0x14057eb22: cmp rax, rcx
    *(bytes<0>*)<sym> = t631;

    // 0x14057eb28: mov dword ptr [rbp - 8], ebx
    *(uint8_t*)0x7fff001fedf8 = t632;
    *(uint32_t*)0x7fff001fedf8 = t633;

    // 0x14057eb35: cmp rax, rcx
    *(bytes<0>*)<sym> = t634;

    // 0x14057eb43: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed00 = v5421;

    // 0x14057eb7a: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fed98 = v4922;

    // 0x14057eb91: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fedef = t635;
    *(uint8_t*)0x7fff001fedee = t636;
    *(uint8_t*)0x7fff001feded = t637;
    *(uint8_t*)0x7fff001fedec = t638;
    *(uint8_t*)0x7fff001fedeb = t639;
    *(uint8_t*)0x7fff001fedea = t640;
    *(uint8_t*)0x7fff001fede9 = t641;
    *(uint64_t*)0x7fff001fede8 = v5535;

    // 0x14057eb9f: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fed87 = t642;
    *(uint8_t*)0x7fff001fed86 = t643;
    *(uint8_t*)0x7fff001fed85 = t644;
    *(uint8_t*)0x7fff001fed84 = t645;
    *(uint8_t*)0x7fff001fed83 = t646;
    *(uint8_t*)0x7fff001fed82 = t647;
    *(uint8_t*)0x7fff001fed81 = t648;
    *(uint64_t*)0x7fff001fed80 = v5417;

    // 0x14057ebb6: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed17 = t649;
    *(uint8_t*)0x7fff001fed16 = t650;
    *(uint8_t*)0x7fff001fed15 = t651;
    *(uint8_t*)0x7fff001fed14 = t652;
    *(uint8_t*)0x7fff001fed13 = t653;
    *(uint8_t*)0x7fff001fed12 = t654;
    *(uint8_t*)0x7fff001fed11 = t655;
    *(uint64_t*)0x7fff001fed10 = v5584;

    // 0x14057ebd7: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedcf = t656;
    *(uint8_t*)0x7fff001fedce = t657;
    *(uint8_t*)0x7fff001fedcd = t658;
    *(uint8_t*)0x7fff001fedcc = t659;
    *(uint8_t*)0x7fff001fedcb = t660;
    *(uint8_t*)0x7fff001fedca = t661;
    *(uint8_t*)0x7fff001fedc9 = t662;
    *(uint64_t*)0x7fff001fedc8 = v5614;

    // 0x14057ebf0: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v5642;

    // 0x14057ec9c: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5379;

    // 0x14057ecab: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fedef = t663;
    *(uint8_t*)0x7fff001fedee = t664;
    *(uint8_t*)0x7fff001feded = t665;
    *(uint8_t*)0x7fff001fedec = t666;
    *(uint8_t*)0x7fff001fedeb = t667;
    *(uint8_t*)0x7fff001fedea = t668;
    *(uint8_t*)0x7fff001fede9 = t669;
    *(uint64_t*)0x7fff001fede8 = v5855;

    // 0x14057ecc4: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fed97 = t670;
    *(uint8_t*)0x7fff001fed96 = t671;
    *(uint8_t*)0x7fff001fed95 = t672;
    *(uint8_t*)0x7fff001fed94 = t673;
    *(uint8_t*)0x7fff001fed93 = t674;
    *(uint8_t*)0x7fff001fed92 = t675;
    *(uint8_t*)0x7fff001fed91 = t676;
    *(uint64_t*)0x7fff001fed90 = v5886;

    // 0x14057eccb: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedbf = t677;
    *(uint8_t*)0x7fff001fedbe = t678;
    *(uint8_t*)0x7fff001fedbd = t679;
    *(uint8_t*)0x7fff001fedbc = t680;
    *(uint8_t*)0x7fff001fedbb = t681;
    *(uint8_t*)0x7fff001fedba = t682;
    *(uint8_t*)0x7fff001fedb9 = t683;
    *(uint64_t*)0x7fff001fedb8 = v5901;

    // 0x14057ece9: cmp r12, rcx
    *(bytes<0>*)<sym> = t684;

    // 0x14057ecf0: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fedfe = t685;
    *(uint8_t*)0x7fff001fedfe = t685;

    // 0x14057ecfe: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed67 = t686;
    *(uint8_t*)0x7fff001fed66 = t687;
    *(uint8_t*)0x7fff001fed65 = t688;
    *(uint8_t*)0x7fff001fed64 = t689;
    *(uint8_t*)0x7fff001fed63 = t690;
    *(uint8_t*)0x7fff001fed62 = t691;
    *(uint8_t*)0x7fff001fed61 = t692;
    *(uint64_t*)0x7fff001fed60 = v5677;

    // 0x14057ed36: cmp r12, rcx
    *(bytes<0>*)<sym> = t693;

    // 0x14057ed3c: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001feda0 = t694;

    // 0x14057ed6e: mov r15d, eax
    *(bytes<0>*)<sym> = t694;

    // 0x14057ed80: cmp r12, rcx
    *(bytes<0>*)<sym> = t695;

    // 0x14057ed86: mov esi, eax
    *(bytes<0>*)<sym> = t696;

    // 0x14057ed88: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = t697;
    *(uint32_t*)0x7fff001fed20 = t696;

    // 0x14057eded: movzx ecx, r15b
    *(bytes<0>*)<sym> = t698;
    *(bytes<0>*)<sym> = t699;

    // 0x14057edf1: and ecx, esi
    *(bytes<0>*)<sym> = t700;

    // 0x14057edf3: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fecef = t701;
    *(uint8_t*)0x7fff001fecee = t702;
    *(uint8_t*)0x7fff001feced = t703;
    *(uint8_t*)0x7fff001fecec = t704;
    *(uint8_t*)0x7fff001feceb = t705;
    *(uint8_t*)0x7fff001fecea = t706;
    *(uint8_t*)0x7fff001fece9 = t707;
    *(uint64_t*)0x7fff001fece8 = v6253;

    // 0x14057ee0d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x216176f0f2d7ab89;

    // 0x14057ee17: mov dword ptr [rbp - 0xdc], esi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x14057ee56: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc6f793a9bb8e9b48;

    // 0x14057ee59: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v5802;

    // 0x14057ee63: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedc7 = t708;
    *(uint8_t*)0x7fff001fedc6 = t709;
    *(uint8_t*)0x7fff001fedc5 = t710;
    *(uint8_t*)0x7fff001fedc4 = t711;
    *(uint8_t*)0x7fff001fedc3 = t712;
    *(uint8_t*)0x7fff001fedc2 = t713;
    *(uint8_t*)0x7fff001fedc1 = t714;
    *(uint64_t*)0x7fff001fedc0 = v6389;

    // 0x14057ee6b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed4f = t715;
    *(uint8_t*)0x7fff001fed4e = t716;
    *(uint8_t*)0x7fff001fed4d = t717;
    *(uint8_t*)0x7fff001fed4c = t718;
    *(uint8_t*)0x7fff001fed4b = t719;
    *(uint8_t*)0x7fff001fed4a = t720;
    *(uint8_t*)0x7fff001fed49 = t721;
    *(uint64_t*)0x7fff001fed48 = v6402;

    // 0x14057ee79: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed38 = v6415;

    // 0x14057ee87: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001feccf = t722;
    *(uint8_t*)0x7fff001fecce = t723;
    *(uint8_t*)0x7fff001feccd = t724;
    *(uint8_t*)0x7fff001feccc = t725;
    *(uint8_t*)0x7fff001feccb = t726;
    *(uint8_t*)0x7fff001fecca = t727;
    *(uint8_t*)0x7fff001fecc9 = t728;
    *(uint64_t*)0x7fff001fecc8 = v6428;

    // 0x14057ee95: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fede7 = t729;
    *(uint8_t*)0x7fff001fede6 = t730;
    *(uint8_t*)0x7fff001fede5 = t731;
    *(uint8_t*)0x7fff001fede4 = t732;
    *(uint8_t*)0x7fff001fede3 = t733;
    *(uint8_t*)0x7fff001fede2 = t734;
    *(uint8_t*)0x7fff001fede1 = t735;
    *(uint64_t*)0x7fff001fede0 = v6441;

    // 0x14057eea7: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001fed78 = v6456;

    // 0x14057eeb2: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fedff = 0x0;

    // 0x14057eec3: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed50 = v6144;

    // 0x14057eef0: mov qword ptr [rdx + rcx], r14
    *(uint8_t*)0x7fff001fefff = t722;
    *(uint8_t*)0x7fff001feffe = t723;
    *(uint8_t*)0x7fff001feffd = t724;
    *(uint8_t*)0x7fff001feffc = t725;
    *(uint8_t*)0x7fff001feffb = t726;
    *(uint8_t*)0x7fff001feffa = t727;
    *(uint8_t*)0x7fff001feff9 = t728;
    *(uint64_t*)0x7fff001feff8 = v6428;

    // 0x14057eef8: mov qword ptr [rbx + rcx], rdx
    *(uint8_t*)0x7fff001feff7 = t736;
    *(uint8_t*)0x7fff001feff6 = t737;
    *(uint8_t*)0x7fff001feff5 = t738;
    *(uint8_t*)0x7fff001feff4 = t739;
    *(uint8_t*)0x7fff001feff3 = t740;
    *(uint8_t*)0x7fff001feff2 = t741;
    *(uint8_t*)0x7fff001feff1 = t742;
    *(uint64_t*)0x7fff001feff0 = v6543;

    // 0x14057ef03: mov edx, r8d
    *(bytes<0>*)<sym> = t743;

    // 0x14057ef18: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xeb574638c1777d1f;

    // 0x14057ef21: mov dword ptr [rbp - 0xd8], esi
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x14057ef56: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fecdf = 0x70;
    *(uint8_t*)0x7fff001fecde = 0x4;
    *(uint8_t*)0x7fff001fecdd = 0xdf;
    *(uint8_t*)0x7fff001fecdc = 0xe8;
    *(uint8_t*)0x7fff001fecdb = 0xa9;
    *(uint8_t*)0x7fff001fecda = 0x6c;
    *(uint8_t*)0x7fff001fecd9 = 0xe4;
    *(uint64_t*)0x7fff001fecd8 = v6663;

    // 0x14057ef75: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedc8 = v6703;

    // 0x14057efb4: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x38;
    *(uint8_t*)0x7fff001fecd6 = 0xd8;
    *(uint8_t*)0x7fff001fecd5 = 0xf9;
    *(uint8_t*)0x7fff001fecd4 = 0x34;
    *(uint8_t*)0x7fff001fecd3 = 0xec;
    *(uint8_t*)0x7fff001fecd2 = 0xc7;
    *(uint8_t*)0x7fff001fecd1 = 0xcb;
    *(uint64_t*)0x7fff001fecd0 = v6784;

    // 0x14057efbf: mov eax, r12d
    *(bytes<0>*)<sym> = t744;

    // 0x14057efc2: mov r14d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t633;

    // 0x14057efc6: and eax, r14d
    *(bytes<0>*)<sym> = t745;

    // 0x14057efc9: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fecf7 = t746;
    *(uint8_t*)0x7fff001fecf6 = t747;
    *(uint8_t*)0x7fff001fecf5 = t748;
    *(uint8_t*)0x7fff001fecf4 = t749;
    *(uint8_t*)0x7fff001fecf3 = t750;
    *(uint8_t*)0x7fff001fecf2 = t751;
    *(uint8_t*)0x7fff001fecf1 = t752;
    *(uint64_t*)0x7fff001fecf0 = v6813;

    // 0x14057f05a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6979;

    // 0x14057f071: cmp r11, rcx
    *(bytes<0>*)<sym> = t753;

    // 0x14057f0a4: and esi, r14d
    *(bytes<0>*)<sym> = t754;

    // 0x14057f0b6: cmp r10, rcx
    *(bytes<0>*)<sym> = t755;

    // 0x14057f0f5: cmp r10, rcx
    *(bytes<0>*)<sym> = t756;

    // 0x14057f100: and ecx, ebx
    *(bytes<0>*)<sym> = t757;

    // 0x14057f102: and ecx, esi
    *(bytes<0>*)<sym> = t758;

    // 0x14057f107: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fed8f = t759;
    *(uint8_t*)0x7fff001fed8e = t760;
    *(uint8_t*)0x7fff001fed8d = t761;
    *(uint8_t*)0x7fff001fed8c = t762;
    *(uint8_t*)0x7fff001fed8b = t763;
    *(uint8_t*)0x7fff001fed8a = t764;
    *(uint8_t*)0x7fff001fed89 = t765;
    *(uint64_t*)0x7fff001fed88 = v7193;

    // 0x14057f13a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fece7 = t766;
    *(uint8_t*)0x7fff001fece6 = t767;
    *(uint8_t*)0x7fff001fece5 = t768;
    *(uint8_t*)0x7fff001fece4 = t769;
    *(uint8_t*)0x7fff001fece3 = t770;
    *(uint8_t*)0x7fff001fece2 = t771;
    *(uint8_t*)0x7fff001fece1 = t772;
    *(uint64_t*)0x7fff001fece0 = v7264;

    // 0x14057f14a: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed68 = v6997;

    // 0x14057f169: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed5f = t773;
    *(uint8_t*)0x7fff001fed5e = t774;
    *(uint8_t*)0x7fff001fed5d = t775;
    *(uint8_t*)0x7fff001fed5c = t776;
    *(uint8_t*)0x7fff001fed5b = t777;
    *(uint8_t*)0x7fff001fed5a = t778;
    *(uint8_t*)0x7fff001fed59 = t779;
    *(uint64_t*)0x7fff001fed58 = v7333;

    // 0x14057f1ea: mov ecx, r14d
    *(bytes<0>*)<sym> = t780;

    // 0x14057f1f0: movzx eax, cl
    *(bytes<0>*)<sym> = t781;
    *(bytes<0>*)<sym> = t782;

    // 0x14057f1f3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fecff = t783;
    *(uint8_t*)0x7fff001fecfe = t784;
    *(uint8_t*)0x7fff001fecfd = t785;
    *(uint8_t*)0x7fff001fecfc = t786;
    *(uint8_t*)0x7fff001fecfb = t787;
    *(uint8_t*)0x7fff001fecfa = t788;
    *(uint8_t*)0x7fff001fecf9 = t789;
    *(uint64_t*)0x7fff001fecf8 = v7484;

    // 0x14057f20d: cmp r11, rcx
    *(bytes<0>*)<sym> = t790;

    // 0x14057f214: mov r11d, edi
    *(bytes<0>*)<sym> = t791;

    // 0x14057f217: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fede8 = t791;

    // 0x14057f251: mov qword ptr [rax + r12], rcx
    *(uint8_t*)0x140377d1f = t792;
    *(uint8_t*)0x140377d1e = t793;
    *(uint8_t*)0x140377d1d = t794;
    *(uint8_t*)0x140377d1c = t795;
    *(uint8_t*)0x140377d1b = t796;
    *(uint8_t*)0x140377d1a = t797;
    *(uint8_t*)0x140377d19 = t798;
    *(uint64_t*)0x140377d18 = v7577;

    // 0x14057f26b: cmp r10, rcx
    *(bytes<0>*)<sym> = t799;

    // 0x14057f2ad: cmp r10, rax
    *(bytes<0>*)<sym> = t800;

    // 0x14057f2b3: mov r12d, edi
    *(bytes<0>*)<sym> = t801;

    // 0x14057f2b9: and edi, ecx
    *(bytes<0>*)<sym> = t802;

    // 0x14057f2bb: mov dword ptr [rbp - 0xd4], edi
    *(uint8_t*)0x7fff001fed2f = t803;
    *(uint8_t*)0x7fff001fed2e = t804;
    *(uint8_t*)0x7fff001fed2d = t805;
    *(uint8_t*)0x7fff001fed2c = t806;
    *(uint32_t*)0x7fff001fed2c = v7718;

    // 0x14057f2c1: mov r9d, ecx
    *(bytes<0>*)<sym> = t807;

    // 0x14057f2c4: and r9d, r14d
    *(bytes<0>*)<sym> = t808;

    // 0x14057f2e9: movzx ecx, r12b
    *(bytes<0>*)<sym> = t809;
    *(bytes<0>*)<sym> = t810;

    // 0x14057f2ed: and r9d, ecx
    *(bytes<0>*)<sym> = t811;

    // 0x14057f2fa: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed67 = t812;
    *(uint8_t*)0x7fff001fed66 = t813;
    *(uint8_t*)0x7fff001fed65 = t814;
    *(uint8_t*)0x7fff001fed64 = t815;
    *(uint8_t*)0x7fff001fed63 = t816;
    *(uint8_t*)0x7fff001fed62 = t817;
    *(uint8_t*)0x7fff001fed61 = t818;
    *(uint64_t*)0x7fff001fed60 = v7805;

    // 0x14057f34c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed5f = t819;
    *(uint8_t*)0x7fff001fed5e = t820;
    *(uint8_t*)0x7fff001fed5d = t821;
    *(uint8_t*)0x7fff001fed5c = t822;
    *(uint8_t*)0x7fff001fed5b = t823;
    *(uint8_t*)0x7fff001fed5a = t824;
    *(uint8_t*)0x7fff001fed59 = t825;
    *(uint64_t*)0x7fff001fed58 = v7921;

    // 0x14057f393: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee17 = t826;
    *(uint8_t*)0x7fff001fee16 = t827;
    *(uint8_t*)0x7fff001fee15 = t828;
    *(uint8_t*)0x7fff001fee14 = t829;
    *(uint8_t*)0x7fff001fee13 = t830;
    *(uint8_t*)0x7fff001fee12 = t831;
    *(uint8_t*)0x7fff001fee11 = t832;
    *(uint64_t*)0x7fff001fee10 = v7929;

    // 0x14057f396: mov qword ptr [rsi + 8], rcx
    *(uint8_t*)0x7fff001fee1f = t833;
    *(uint8_t*)0x7fff001fee1e = t834;
    *(uint8_t*)0x7fff001fee1d = t835;
    *(uint8_t*)0x7fff001fee1c = t836;
    *(uint8_t*)0x7fff001fee1b = t837;
    *(uint8_t*)0x7fff001fee1a = t838;
    *(uint8_t*)0x7fff001fee19 = t839;
    *(uint64_t*)0x7fff001fee18 = v7986;

    // 0x14057f3b8: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fed97 = t840;
    *(uint8_t*)0x7fff001fed96 = t841;
    *(uint8_t*)0x7fff001fed95 = t842;
    *(uint8_t*)0x7fff001fed94 = t843;
    *(uint8_t*)0x7fff001fed93 = t844;
    *(uint8_t*)0x7fff001fed92 = t845;
    *(uint8_t*)0x7fff001fed91 = t846;
    *(uint64_t*)0x7fff001fed90 = v7975;

    // 0x14057f3c0: mov qword ptr [rsi + 0xa8], rcx
    *(uint8_t*)0x7fff001feebf = t847;
    *(uint8_t*)0x7fff001feebe = t848;
    *(uint8_t*)0x7fff001feebd = t849;
    *(uint8_t*)0x7fff001feebc = t850;
    *(uint8_t*)0x7fff001feebb = t851;
    *(uint8_t*)0x7fff001feeba = t852;
    *(uint8_t*)0x7fff001feeb9 = t853;
    *(uint64_t*)0x7fff001feeb8 = v8052;

    // 0x14057f3c7: mov eax, r12d
    *(bytes<0>*)<sym> = t854;

    // 0x14057f3db: movzx eax, al
    *(bytes<0>*)<sym> = t855;
    *(bytes<0>*)<sym> = t856;

    // 0x14057f4eb: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fedd8 = v8384;

    // 0x14057f4f6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed4f = t857;
    *(uint8_t*)0x7fff001fed4e = t858;
    *(uint8_t*)0x7fff001fed4d = t859;
    *(uint8_t*)0x7fff001fed4c = t860;
    *(uint8_t*)0x7fff001fed4b = t861;
    *(uint8_t*)0x7fff001fed4a = t862;
    *(uint8_t*)0x7fff001fed49 = t863;
    *(uint64_t*)0x7fff001fed48 = v8411;

    // 0x14057f507: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed3f = t864;
    *(uint8_t*)0x7fff001fed3e = t865;
    *(uint8_t*)0x7fff001fed3d = t866;
    *(uint8_t*)0x7fff001fed3c = t867;
    *(uint8_t*)0x7fff001fed3b = t868;
    *(uint8_t*)0x7fff001fed3a = t869;
    *(uint8_t*)0x7fff001fed39 = t870;
    *(uint64_t*)0x7fff001fed38 = v8426;

    // 0x14057f519: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed57 = t871;
    *(uint8_t*)0x7fff001fed56 = t872;
    *(uint8_t*)0x7fff001fed55 = t873;
    *(uint8_t*)0x7fff001fed54 = t874;
    *(uint8_t*)0x7fff001fed53 = t875;
    *(uint8_t*)0x7fff001fed52 = t876;
    *(uint8_t*)0x7fff001fed51 = t877;
    *(uint64_t*)0x7fff001fed50 = v8447;

    // 0x14057f526: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed6f = t878;
    *(uint8_t*)0x7fff001fed6e = t879;
    *(uint8_t*)0x7fff001fed6d = t880;
    *(uint8_t*)0x7fff001fed6c = t881;
    *(uint8_t*)0x7fff001fed6b = t882;
    *(uint8_t*)0x7fff001fed6a = t883;
    *(uint8_t*)0x7fff001fed69 = t884;
    *(uint64_t*)0x7fff001fed68 = v8470;

    // 0x14057f550: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedcf = t885;
    *(uint8_t*)0x7fff001fedce = t886;
    *(uint8_t*)0x7fff001fedcd = t887;
    *(uint8_t*)0x7fff001fedcc = t888;
    *(uint8_t*)0x7fff001fedcb = t889;
    *(uint8_t*)0x7fff001fedca = t890;
    *(uint8_t*)0x7fff001fedc9 = t891;
    *(uint64_t*)0x7fff001fedc8 = v8538;

    // 0x14057f582: mov eax, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t696;

    // 0x14057f58b: movzx eax, al
    *(bytes<0>*)<sym> = t892;
    *(bytes<0>*)<sym> = t893;

    // 0x14057f58e: mov ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t694;

    // 0x14057f591: and ecx, eax
    *(bytes<0>*)<sym> = t894;

    // 0x14057f59e: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedc7 = t895;
    *(uint8_t*)0x7fff001fedc6 = t896;
    *(uint8_t*)0x7fff001fedc5 = t897;
    *(uint8_t*)0x7fff001fedc4 = t898;
    *(uint8_t*)0x7fff001fedc3 = t899;
    *(uint8_t*)0x7fff001fedc2 = t900;
    *(uint8_t*)0x7fff001fedc1 = t901;
    *(uint64_t*)0x7fff001fedc0 = v8619;

    // 0x14057f5d7: mov r14d, r9d
    *(bytes<0>*)<sym> = t902;

    // 0x14057f5da: sub r14d, eax
    *(bytes<0>*)<sym> = t903;

    // 0x14057f5dd: imul r14d, ecx
    *(bytes<0>*)<sym> = t904;

    // 0x14057f5e1: add r14d, eax
    *(bytes<0>*)<sym> = t905;

    // 0x14057f5e4: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fede7 = t906;
    *(uint8_t*)0x7fff001fede6 = t907;
    *(uint8_t*)0x7fff001fede5 = t908;
    *(uint8_t*)0x7fff001fede4 = t909;
    *(uint8_t*)0x7fff001fede3 = t910;
    *(uint8_t*)0x7fff001fede2 = t911;
    *(uint8_t*)0x7fff001fede1 = t912;
    *(uint64_t*)0x7fff001fede0 = v8704;

    // 0x14057f5f0: sub r9d, eax
    *(bytes<0>*)<sym> = t913;

    // 0x14057f5f3: imul r9d, ecx
    *(bytes<0>*)<sym> = t914;

    // 0x14057f5f7: add r9d, eax
    *(bytes<0>*)<sym> = t915;

    // 0x14057f5fa: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fed9f = t916;
    *(uint8_t*)0x7fff001fed9e = t917;
    *(uint8_t*)0x7fff001fed9d = t918;
    *(uint8_t*)0x7fff001fed9c = t919;
    *(uint8_t*)0x7fff001fed9b = t920;
    *(uint8_t*)0x7fff001fed9a = t921;
    *(uint8_t*)0x7fff001fed99 = t922;
    *(uint64_t*)0x7fff001fed98 = v8752;

    // 0x14057f5fe: mov esi, r15d
    *(bytes<0>*)<sym> = t923;

    // 0x14057f601: sub esi, r14d
    *(bytes<0>*)<sym> = t924;

    // 0x14057f60d: sub r15d, r9d
    *(bytes<0>*)<sym> = t925;

    // 0x14057f61f: mov r9d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t633;

    // 0x14057f628: mov dword ptr [rbp - 0x30], edi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14057f62d: sub ecx, edx
    *(bytes<0>*)<sym> = t926;

    // 0x14057f62f: imul ecx, eax
    *(bytes<0>*)<sym> = t927;

    // 0x14057f632: mov edi, r12d
    *(bytes<0>*)<sym> = t854;

    // 0x14057f635: and edi, 1
    *(bytes<0>*)<sym> = t928;

    // 0x14057f638: mov dword ptr [rbp - 0xc], edi
    *(uint8_t*)0x7fff001fedf7 = t929;
    *(uint8_t*)0x7fff001fedf6 = t930;
    *(uint8_t*)0x7fff001fedf5 = t931;
    *(uint8_t*)0x7fff001fedf4 = t932;
    *(uint32_t*)0x7fff001fedf4 = v8870;

    // 0x14057f63b: and r9d, edi
    *(bytes<0>*)<sym> = t933;

    // 0x14057f63e: add ecx, edx
    *(bytes<0>*)<sym> = t934;

    // 0x14057f64a: sub r11d, ecx
    *(bytes<0>*)<sym> = t935;

    // 0x14057f64d: imul r11d, r9d
    *(bytes<0>*)<sym> = t936;

    // 0x14057f654: add r11d, ecx
    *(bytes<0>*)<sym> = t937;

    // 0x14057f65f: sub ebx, edx
    *(bytes<0>*)<sym> = t938;

    // 0x14057f661: imul ebx, eax
    *(bytes<0>*)<sym> = t939;

    // 0x14057f664: add ebx, edx
    *(bytes<0>*)<sym> = t940;

    // 0x14057f66d: sub eax, ebx
    *(bytes<0>*)<sym> = t941;

    // 0x14057f66f: imul eax, r9d
    *(bytes<0>*)<sym> = t942;

    // 0x14057f673: add eax, ebx
    *(bytes<0>*)<sym> = t943;

    // 0x14057f6be: mov eax, r13d
    *(bytes<0>*)<sym> = t944;

    // 0x14057f6c5: sub eax, edx
    *(bytes<0>*)<sym> = t945;

    // 0x14057f6ca: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8785;

    // 0x14057f6d1: imul eax, edi
    *(bytes<0>*)<sym> = t946;

    // 0x14057f6d4: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fedfb = t947;
    *(uint8_t*)0x7fff001fedfa = t948;
    *(uint8_t*)0x7fff001fedf9 = t949;
    *(uint8_t*)0x7fff001fedf8 = t950;
    *(uint32_t*)0x7fff001fedf8 = v9094;

    // 0x14057f6df: sub r13d, esi
    *(bytes<0>*)<sym> = t951;

    // 0x14057f6e5: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8805;

    // 0x14057f6ec: imul r13d, edi
    *(bytes<0>*)<sym> = t952;

    // 0x14057f6fa: mov dword ptr [rbp - 0x2c], r11d
    *(uint8_t*)0x7fff001fedd7 = t953;
    *(uint8_t*)0x7fff001fedd6 = t954;
    *(uint8_t*)0x7fff001fedd5 = t955;
    *(uint8_t*)0x7fff001fedd4 = t956;
    *(uint32_t*)0x7fff001fedd4 = v8922;

    // 0x14057f6fe: sub r15d, r11d
    *(bytes<0>*)<sym> = t957;

    // 0x14057f70c: sub ecx, r8d
    *(bytes<0>*)<sym> = t958;

    // 0x14057f712: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fed7f = t959;
    *(uint8_t*)0x7fff001fed7e = t960;
    *(uint8_t*)0x7fff001fed7d = t961;
    *(uint8_t*)0x7fff001fed7c = t962;
    *(uint8_t*)0x7fff001fed7b = t963;
    *(uint8_t*)0x7fff001fed7a = t964;
    *(uint8_t*)0x7fff001fed79 = t965;
    *(uint64_t*)0x7fff001fed78 = v9000;

    // 0x14057f71f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9207;

    // 0x14057f723: mov r12d, r14d
    *(bytes<0>*)<sym> = t966;

    // 0x14057f726: sub r12d, edx
    *(bytes<0>*)<sym> = t967;

    // 0x14057f730: sub r12d, r9d
    *(bytes<0>*)<sym> = t968;

    // 0x14057f73b: sub r14d, esi
    *(bytes<0>*)<sym> = t969;

    // 0x14057f744: sub r14d, r13d
    *(bytes<0>*)<sym> = t970;

    // 0x14057f75b: add qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedcf = t971;
    *(uint8_t*)0x7fff001fedce = t972;
    *(uint8_t*)0x7fff001fedcd = t973;
    *(uint8_t*)0x7fff001fedcc = t974;
    *(uint8_t*)0x7fff001fedcb = t975;
    *(uint8_t*)0x7fff001fedca = t976;
    *(uint8_t*)0x7fff001fedc9 = t977;
    *(uint64_t*)0x7fff001fedc8 = t429;

    // 0x14057f766: sub ecx, edi
    *(bytes<0>*)<sym> = t978;

    // 0x14057f76f: imul ecx, esi
    *(bytes<0>*)<sym> = t979;

    // 0x14057f772: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fed77 = t980;
    *(uint8_t*)0x7fff001fed76 = t981;
    *(uint8_t*)0x7fff001fed75 = t982;
    *(uint8_t*)0x7fff001fed74 = t983;
    *(uint8_t*)0x7fff001fed73 = t984;
    *(uint8_t*)0x7fff001fed72 = t985;
    *(uint8_t*)0x7fff001fed71 = t986;
    *(uint64_t*)0x7fff001fed70 = v9345;

    // 0x14057f779: sub eax, r11d
    *(bytes<0>*)<sym> = t987;

    // 0x14057f77f: imul eax, esi
    *(bytes<0>*)<sym> = t988;

    // 0x14057f782: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fedaf = t989;
    *(uint8_t*)0x7fff001fedae = t990;
    *(uint8_t*)0x7fff001fedad = t991;
    *(uint8_t*)0x7fff001fedac = t992;
    *(uint8_t*)0x7fff001fedab = t993;
    *(uint8_t*)0x7fff001fedaa = t994;
    *(uint8_t*)0x7fff001feda9 = t995;
    *(uint64_t*)0x7fff001feda8 = v9378;

    // 0x14057f786: mov r11d, r10d
    *(bytes<0>*)<sym> = t996;

    // 0x14057f789: sub r11d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t997;

    // 0x14057f791: sub r11d, r9d
    *(bytes<0>*)<sym> = t998;

    // 0x14057f797: imul r11d, esi
    *(bytes<0>*)<sym> = t999;

    // 0x14057f7a2: sub r10d, edx
    *(bytes<0>*)<sym> = t1000;

    // 0x14057f7a9: sub r10d, r13d
    *(bytes<0>*)<sym> = t1001;

    // 0x14057f7af: imul r10d, eax
    *(bytes<0>*)<sym> = t1002;

    // 0x14057f7b3: or qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed07 = t1003;
    *(uint8_t*)0x7fff001fed06 = t1004;
    *(uint8_t*)0x7fff001fed05 = t1005;
    *(uint8_t*)0x7fff001fed04 = t1006;
    *(uint8_t*)0x7fff001fed03 = t1007;
    *(uint8_t*)0x7fff001fed02 = t1008;
    *(uint8_t*)0x7fff001fed01 = t1009;
    *(uint64_t*)0x7fff001fed00 = t480;

    // 0x14057f7ed: mov qword ptr [rcx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef07 = t1010;
    *(uint8_t*)0x7fff001fef06 = t1011;
    *(uint8_t*)0x7fff001fef05 = t1012;
    *(uint8_t*)0x7fff001fef04 = t1013;
    *(uint8_t*)0x7fff001fef03 = t1014;
    *(uint8_t*)0x7fff001fef02 = t1015;
    *(uint8_t*)0x7fff001fef01 = t1016;
    *(uint64_t*)0x7fff001fef00 = v9548;

    // 0x14057f80c: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef37 = t1017;
    *(uint8_t*)0x7fff001fef36 = t1018;
    *(uint8_t*)0x7fff001fef35 = t1019;
    *(uint8_t*)0x7fff001fef34 = t1020;
    *(uint8_t*)0x7fff001fef33 = t1021;
    *(uint8_t*)0x7fff001fef32 = t1022;
    *(uint8_t*)0x7fff001fef31 = t1023;
    *(uint64_t*)0x7fff001fef30 = v9585;

    // 0x14057f817: mov qword ptr [rcx + 0x170], rax
    *(uint8_t*)0x7fff001fef87 = t1024;
    *(uint8_t*)0x7fff001fef86 = t1025;
    *(uint8_t*)0x7fff001fef85 = t1026;
    *(uint8_t*)0x7fff001fef84 = t1027;
    *(uint8_t*)0x7fff001fef83 = t1028;
    *(uint8_t*)0x7fff001fef82 = t1029;
    *(uint8_t*)0x7fff001fef81 = t1030;
    *(uint64_t*)0x7fff001fef80 = v9604;

    // 0x14057f828: and ebx, eax
    *(bytes<0>*)<sym> = t1031;

    // 0x14057f82a: mov ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t791;

    // 0x14057f82d: and ecx, eax
    *(bytes<0>*)<sym> = t1032;

    // 0x14057f82f: and ecx, dword ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = t1033;

    // 0x14057f835: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fedeb = t1034;
    *(uint8_t*)0x7fff001fedea = t1035;
    *(uint8_t*)0x7fff001fede9 = t1036;
    *(uint32_t*)0x7fff001fede8 = v9640;

    // 0x14057f864: mov edi, edx
    *(bytes<0>*)<sym> = t1037;

    // 0x14057f86d: sub edi, r8d
    *(bytes<0>*)<sym> = t1038;

    // 0x14057f87a: sub edi, r9d
    *(bytes<0>*)<sym> = t1039;

    // 0x14057f87d: imul edi, ebx
    *(bytes<0>*)<sym> = t1040;

    // 0x14057f880: mov dword ptr [rbp - 0xc], ebx
    *(uint8_t*)0x7fff001fedf7 = t1041;
    *(uint8_t*)0x7fff001fedf6 = t1042;
    *(uint8_t*)0x7fff001fedf5 = t1043;
    *(uint8_t*)0x7fff001fedf4 = t1044;
    *(uint32_t*)0x7fff001fedf4 = v9621;

    // 0x14057f883: mov esi, ecx
    *(bytes<0>*)<sym> = t1045;

    // 0x14057f885: sub esi, r8d
    *(bytes<0>*)<sym> = t1046;

    // 0x14057f88a: sub esi, r9d
    *(bytes<0>*)<sym> = t1047;

    // 0x14057f88d: sub esi, edi
    *(bytes<0>*)<sym> = t1048;

    // 0x14057f88f: imul esi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t1049;

    // 0x14057f89b: sub edx, eax
    *(bytes<0>*)<sym> = t1050;

    // 0x14057f8a8: sub edx, r9d
    *(bytes<0>*)<sym> = t1051;

    // 0x14057f8ae: sub edx, r11d
    *(bytes<0>*)<sym> = t1052;

    // 0x14057f8b1: imul edx, ebx
    *(bytes<0>*)<sym> = t1053;

    // 0x14057f8b8: sub ecx, eax
    *(bytes<0>*)<sym> = t1054;

    // 0x14057f8bd: sub ecx, r9d
    *(bytes<0>*)<sym> = t1055;

    // 0x14057f8c3: sub ecx, r11d
    *(bytes<0>*)<sym> = t1056;

    // 0x14057f8c6: sub ecx, edx
    *(bytes<0>*)<sym> = t1057;

    // 0x14057f8cb: imul ecx, ebx
    *(bytes<0>*)<sym> = t1058;

    // 0x14057f8ce: or ebx, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t1059;

    // 0x14057f8d5: xor eax, 0xc06b90ee
    *(bytes<0>*)<sym> = t1060;

    // 0x14057f8de: sub eax, r9d
    *(bytes<0>*)<sym> = t1061;

    // 0x14057f8eb: sub eax, r8d
    *(bytes<0>*)<sym> = t1062;

    // 0x14057f8ee: add eax, 0xc2a1c372
    *(bytes<0>*)<sym> = t1063;

    // 0x14057f8f3: imul eax, ebx
    *(bytes<0>*)<sym> = t1064;

    // 0x14057f8f9: add r15d, r8d
    *(bytes<0>*)<sym> = t1065;

    // 0x14057f8fc: add r15d, eax
    *(bytes<0>*)<sym> = t1066;

    // 0x14057f906: mov dword ptr [r8 + 0x198], r15d
    *(uint8_t*)0x7fff001fefab = t1067;
    *(uint8_t*)0x7fff001fefaa = t1068;
    *(uint8_t*)0x7fff001fefa9 = t1069;
    *(uint32_t*)0x7fff001fefa8 = v9989;

    // 0x14057f917: add eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t1070;

    // 0x14057f91a: add eax, edi
    *(bytes<0>*)<sym> = t1071;

    // 0x14057f91c: add eax, esi
    *(bytes<0>*)<sym> = t1072;

    // 0x14057f91e: mov dword ptr [r8 + 0x19c], eax
    *(uint8_t*)0x7fff001fefaf = t1073;
    *(uint8_t*)0x7fff001fefae = t1074;
    *(uint8_t*)0x7fff001fefad = t1075;
    *(uint8_t*)0x7fff001fefac = t1076;
    *(uint32_t*)0x7fff001fefac = v10035;

    // 0x14057f92f: add eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t1077;

    // 0x14057f935: add eax, r11d
    *(bytes<0>*)<sym> = t1078;

    // 0x14057f938: add eax, edx
    *(bytes<0>*)<sym> = t1079;

    // 0x14057f93a: add ecx, eax
    *(bytes<0>*)<sym> = t1080;

    // 0x14057f93c: mov dword ptr [r8 + 0x1a0], ecx
    *(uint8_t*)0x7fff001fefb3 = t1081;
    *(uint8_t*)0x7fff001fefb2 = t1082;
    *(uint8_t*)0x7fff001fefb1 = t1083;
    *(uint32_t*)0x7fff001fefb0 = v10098;

    // 0x14057f94d: add eax, r13d
    *(bytes<0>*)<sym> = t1084;

    // 0x14057f953: add r10d, eax
    *(bytes<0>*)<sym> = t1085;

    // 0x14057f956: mov dword ptr [r8 + 0x1a4], r10d
    *(uint8_t*)0x7fff001fefb7 = t1086;
    *(uint8_t*)0x7fff001fefb6 = t1087;
    *(uint8_t*)0x7fff001fefb5 = t1088;
    *(uint8_t*)0x7fff001fefb4 = t1089;
    *(uint32_t*)0x7fff001fefb4 = v10143;

    // 0x14057f974: mov qword ptr [r8 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefbf = t1090;
    *(uint8_t*)0x7fff001fefbe = t1091;
    *(uint8_t*)0x7fff001fefbd = t1092;
    *(uint8_t*)0x7fff001fefbc = t1093;
    *(uint8_t*)0x7fff001fefbb = t1094;
    *(uint8_t*)0x7fff001fefba = t1095;
    *(uint8_t*)0x7fff001fefb9 = t1096;
    *(uint64_t*)0x7fff001fefb8 = v10171;

    // 0x14057f984: movzx eax, al
    *(bytes<0>*)<sym> = t1097;
    *(bytes<0>*)<sym> = t1098;

    // 0x14057f987: and eax, 1
    *(bytes<0>*)<sym> = t1099;
```
