# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MORPHOGEN.webp

Name: fm1-MORPHOGEN
Version: 0.7.0
Release: 1%{?dist}
Summary: A synth that writes its own music, and lets you steer. Voices drift apart and meet on every chord, over bass, lines and rhythms that keep changing. 24 scenes from dub techno to gamelan, piano keys, six live effects, and 36 visual worlds moved by the music. Follows a MIDI clock.
License: MPL-2.0
URL: https://github.com/sedoy26/morphogen
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/morphogen-0.7.0.fwsc

%description
A synth that writes its own music, and lets you steer. Voices drift apart and meet on every chord, over bass, lines and rhythms that keep changing. 24 scenes from dub techno to gamelan, piano keys, six live effects, and 36 visual worlds moved by the music. Follows a MIDI clock.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.7.0-1
- update to Wed Dec 30 2026-1