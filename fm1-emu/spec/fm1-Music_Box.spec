# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Music_Box.webp

Name: fm1-Music_Box
Version: 3.1.1
Release: 1%{?dist}
Summary: A cylinder music box for the FM-1. Sixteen tunes come pinned and ready to play, with five combs from single to zither. Pin your own tunes from the keys, tune all 27 teeth, copy phrases, or play the comb as a synth or an arpeggiator. It plays in the browser too.
License: MPL-2.0
URL: https://github.com/tecgirl/music-box
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/musicbox-3.1.1.fwsc

%description
A cylinder music box for the FM-1. Sixteen tunes come pinned and ready to play, with five combs from single to zither. Pin your own tunes from the keys, tune all 27 teeth, copy phrases, or play the comb as a synth or an arpeggiator. It plays in the browser too.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 3.1.1-1
- update to Wed Dec 30 2026-1