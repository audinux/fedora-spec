# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MOSS-1.webp

Name: fm1-MOSS-1
Version: 1.0
Release: 1%{?dist}
Summary: Ambient firmware: lofi chords, nature scenes and generative pads and bells, each with its own pixel picture. Play and the music follows: notes loop in an eight layer looper, each layer in its own voice. Build any chord progression or play whole chords live, program your own drums and a bass line…
License: MPL-2.0
URL: https://github.com/theowecker/fm1-moss
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/moss1-1.0.fwsc

%description
Ambient firmware: lofi chords, nature scenes and generative pads and bells, each with its own pixel picture. Play and the music follows: notes loop in an eight layer looper, each layer in its own voice. Build any chord progression or play whole chords live, program your own drums and a bass line…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Wed Dec 30 2026-1