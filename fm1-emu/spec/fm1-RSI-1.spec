# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-RSI-1.webp

Name: fm1-RSI-1
Version: 0.11
Release: 1.beta%{?dist}
Summary: A synth that writes a song by rewriting it: it starts as one beep, and while it plays, the notes, the sounds, and the editor that does the rewriting all improve. Twelve styles from house to shoegaze and bossa, a songbook, and song codes to share. A browser studio runs the same code.
License: GPL-3.0
URL: https://github.com/sfrey/rsi-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/rsi1-0.11-beta.fwsc

%description
A synth that writes a song by rewriting it: it starts as one beep, and while it plays, the notes, the sounds, and the editor that does the rewriting all improve. Twelve styles from house to shoegaze and bossa, a songbook, and song codes to share. A browser studio runs the same code.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.11-1.beta
- update to Wed Dec 30 2026-1